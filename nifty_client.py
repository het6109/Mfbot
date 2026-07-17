#!/usr/bin/env python3
"""
nifty_client.py

Lightweight client for downloading historical NIFTY Total Return Index (TRI)
data directly from the official NIFTY Indices website.

This replaces the broken nsepython.index_total_returns() API while
returning data in the exact same format expected by the rest of the project.

Usage
-----

from nifty_client import NiftyClient

client = NiftyClient()

df = client.index_total_returns(
    "NIFTY 50",
    "01-Jan-2024",
    "31-Jan-2024"
)
"""

from __future__ import annotations

import time
from typing import Optional

import pandas as pd
import requests


class NiftyClient:
    """
    Client for downloading historical Total Return Index (TRI)
    data from the official NIFTY Indices website.
    """

    BASE_URL = "https://www.niftyindices.com"

    API_URL = (
        BASE_URL
        + "/BackPage/getHistoricaldatatabletoString"
    )

    DEFAULT_TIMEOUT = 30

    MAX_RETRIES = 3

    RETRY_DELAY = 2

    def __init__(self) -> None:
        self.session = requests.Session()

        self.session.headers.update(
            {
                "Accept": "application/json, text/javascript, */*; q=0.01",
                "Content-Type": "application/json; charset=UTF-8",
                "Origin": "https://www.niftyindices.com",
                "Referer": "https://www.niftyindices.com/reports",
                "User-Agent": (
                    "Mozilla/5.0 "
                    "(Macintosh; Intel Mac OS X 10_15_7) "
                    "AppleWebKit/537.36 "
                    "(KHTML, like Gecko) "
                    "Chrome/149.0.0.0 Safari/537.36"
                ),
                "X-Requested-With": "XMLHttpRequest",
            }
        )

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _build_payload(
        symbol: str,
        start_date: str,
        end_date: str,
    ) -> dict:
        """
        Build the payload expected by the NIFTY API.
        """

        return {
            "cinfo": (
                "{'name':'"
                + symbol
                + "','startDate':'"
                + start_date
                + "','endDate':'"
                + end_date
                + "','indexName':'"
                + symbol
                + "'}"
            )
        }

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def index_total_returns(
        self,
        symbol: str,
        start_date: str,
        end_date: str,
    ) -> pd.DataFrame:
        """
        Fetch Total Return Index history.

        Parameters
        ----------
        symbol
            Example:
                NIFTY 50
                NIFTY MIDCAP 150

        start_date
            DD-Mon-YYYY

        end_date
            DD-Mon-YYYY

        Returns
        -------
        pandas.DataFrame

        Columns:
            Date
            TotalReturnsIndex
        """

        payload = self._build_payload(
            symbol,
            start_date,
            end_date,
        )

        last_error: Optional[Exception] = None

        for attempt in range(self.MAX_RETRIES):

            try:

                response = self.session.post(
                    self.API_URL,
                    json=payload,
                    timeout=self.DEFAULT_TIMEOUT,
                )

                response.raise_for_status()

                try:
                    raw = response.json()

                except ValueError:
                    raise RuntimeError(
                        "NIFTY API returned an invalid JSON response.\n"
                        f"Status       : {response.status_code}\n"
                        f"Content-Type : {response.headers.get('Content-Type')}\n"
                        f"Response:\n{response.text[:500]}"
                    )

                if not isinstance(raw, list):
                    raise RuntimeError(
                        "Unexpected response format received from the "
                        "NIFTY historical data endpoint."
                    )

                df = pd.DataFrame(raw)

                if df.empty:
                    return pd.DataFrame(
                        columns=["Date", "TotalReturnsIndex"]
                    )

                required_columns = {
                    "HistoricalDate",
                    "CLOSE",
                }

                missing = required_columns - set(df.columns)

                if missing:
                    raise RuntimeError(
                        f"Missing columns in API response: {missing}"
                    )

                df = df.rename(
                    columns={
                        "HistoricalDate": "Date",
                        "CLOSE": "TotalReturnsIndex",
                    }
                )

                # Convert close values to numeric
                df["TotalReturnsIndex"] = (
                    df["TotalReturnsIndex"]
                    .astype(str)
                    .str.replace(",", "", regex=False)
                    .astype(float)
                )

                return df[
                    [
                        "Date",
                        "TotalReturnsIndex",
                    ]
                ]

            except Exception as exc:

                last_error = exc

                if attempt + 1 < self.MAX_RETRIES:
                    time.sleep(self.RETRY_DELAY)

        raise RuntimeError(
            f"Failed to fetch TRI data for '{symbol}' "
            f"between {start_date} and {end_date}."
        ) from last_error