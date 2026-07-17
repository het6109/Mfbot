"""
Repository for all mutual fund related database operations.
"""

from agent.models.fund import Fund
from agent.repositories.base import BaseRepository
from agent.models.nav_history import NavHistory


class FundRepository(BaseRepository):
    """
    Repository responsible for retrieving mutual fund
    information from the database.
    """

    SEARCH_QUERY = """
    SELECT
        scheme_code,
        scheme_name,
        amc_name,
        category,
        benchmark
    FROM schemes
    WHERE
        scheme_name LIKE ?
        OR amc_name LIKE ?
    ORDER BY scheme_name
    LIMIT 20
    """

    GET_NAV_HISTORY_QUERY = """
    SELECT

        scheme_code,

        nav_date,

        nav

    FROM nav_history

    WHERE scheme_code = ?

    ORDER BY nav_date
    """

    BEST_MATCH_QUERY = """
    SELECT
        scheme_code,
        scheme_name,
        amc_name,
        category,
        benchmark
    FROM schemes
    WHERE
        scheme_name LIKE ?
        OR amc_name LIKE ?
    ORDER BY
        CASE
            WHEN LOWER(scheme_name) = LOWER(?) THEN 1
            WHEN LOWER(amc_name) = LOWER(?) THEN 2
            ELSE 3
        END,
        LENGTH(scheme_name),
        scheme_name
    LIMIT 1
    """

    GET_BY_CODE_QUERY = """
    SELECT
        scheme_code,
        scheme_name,
        amc_name,
        category,
        benchmark,
        benchmark_2,
        fund_manager,
        inception_date,
        first_nav_date,
        last_nav_date
    FROM schemes
    WHERE scheme_code = ?
    """

    GET_BY_CATEGORY_QUERY = """
    SELECT
        scheme_code,
        scheme_name,
        amc_name,
        category,
        benchmark
    FROM schemes
    WHERE category = ?
    ORDER BY scheme_name
    """

    GET_BY_AMC_QUERY = """
    SELECT
        scheme_code,
        scheme_name,
        amc_name,
        category,
        benchmark
    FROM schemes
    WHERE amc_name = ?
    ORDER BY scheme_name
    """

    # ------------------------------------------------------------------

    def search(
        self,
        keyword: str,
    ) -> list[Fund]:
        """
        Search funds using a scheme name or AMC name.
        Returns up to 20 matching funds.
        """

        like = f"%{keyword}%"

        return self.many(
            Fund,
            self.SEARCH_QUERY,
            (
                like,
                like,
            ),
        )

    # ------------------------------------------------------------------
    def get_nav_history(
        self,
        scheme_code: int,
    ) -> list[NavHistory]:
        """
        Retrieve complete NAV history for a fund.
        """

        return self.many(
            NavHistory,
            self.GET_NAV_HISTORY_QUERY,
            (
                scheme_code,
            ),
        )
    def find_best_match(
        self,
        query: str,
    ) -> Fund | None:
        """
        Return the single best matching fund for a user query.

        This method is intended for AI workflows where the
        user expects one fund rather than a list of matches.
        """

        like = f"%{query}%"

        return self.first(
            Fund,
            self.BEST_MATCH_QUERY,
            (
                like,
                like,
                query,
                query,
            ),
        )

    # ------------------------------------------------------------------

    def get_by_code(
        self,
        scheme_code: int,
    ) -> Fund | None:
        """
        Retrieve a fund using its AMFI scheme code.
        """

        return self.first(
            Fund,
            self.GET_BY_CODE_QUERY,
            (
                scheme_code,
            ),
        )

    # ------------------------------------------------------------------

    def get_by_category(
        self,
        category: str,
    ) -> list[Fund]:
        """
        Retrieve all funds belonging to a category.
        """

        return self.many(
            Fund,
            self.GET_BY_CATEGORY_QUERY,
            (
                category,
            ),
        )

    # ------------------------------------------------------------------

    def get_by_amc(
        self,
        amc: str,
    ) -> list[Fund]:
        """
        Retrieve all funds managed by an AMC.
        """

        return self.many(
            Fund,
            self.GET_BY_AMC_QUERY,
            (
                amc,
            ),
        )
    def search_candidates(
        self,
        query: str,
    ) -> list[Fund]:
        """
        Return candidate funds matching a user query.
        """

        sql = """
        SELECT
            scheme_code,
            scheme_name,
            amc_name,
            category,
            benchmark,
            benchmark_2,
            fund_manager,
            inception_date,
            first_nav_date,
            last_nav_date
        FROM schemes
        WHERE
            scheme_name LIKE ?
        ORDER BY scheme_name
        LIMIT 30
        """

        like = f"%{query}%"

        return self.many(
            Fund,
            sql,
            (like,),
        )

    def find_equivalent_schemes(
        self,
        scheme_code: int,
    ) -> list[Fund]:
        """
        Find schemes belonging to the same fund family.

        Currently this uses the same AMC and category.
        Later we can improve this with better matching.
        """

        sql = """
        SELECT
            s2.scheme_code,
            s2.scheme_name,
            s2.amc_name,
            s2.category,
            s2.benchmark,
            s2.benchmark_2,
            s2.fund_manager,
            s2.inception_date,
            s2.first_nav_date,
            s2.last_nav_date

        FROM schemes s1

        JOIN schemes s2
            ON s1.amc_name = s2.amc_name
        AND s1.category = s2.category

        WHERE s1.scheme_code = ?
        AND s2.scheme_code != s1.scheme_code

        ORDER BY s2.scheme_name
        """

        return self.many(
            Fund,
            sql,
            (scheme_code,),
        )