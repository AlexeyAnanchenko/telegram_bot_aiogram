import psycopg

from psycopg import sql, Cursor, Connection
from typing import Any, List, Mapping, Sequence, Tuple


class DatabaseManager:

    def __init__(self, dsn: str) -> None:
        self.conn: Connection = psycopg.connect(dsn)
        self.cur: Cursor = self.conn.cursor()

    def create_tables(self) -> None:
        self.query(sql.SQL("""
            CREATE TABLE IF NOT EXISTS public.products (
               idx text,
               title text,
               body text,
               photo bytea,
               price integer,
               tag text
            );
        """))
        self.query(sql.SQL("""
            CREATE TABLE IF NOT EXISTS public.orders (
               cid integer,
               usr_name text,
               usr_address text,
               products text
            );
        """))
        self.query(sql.SQL("""
            CREATE TABLE IF NOT EXISTS public.cart (
               cid integer,
               idx text,
               quantity integer
            );
        """))
        self.query(sql.SQL("""
            CREATE TABLE IF NOT EXISTS public.categories (
               idx text,
               title text
            );
        """))
        self.query(sql.SQL("""
            CREATE TABLE IF NOT EXISTS public.questions (
               cid integer,
               question text
            );
        """))

    def query(
        self,
        arg: sql.SQL,
        values: Sequence[Any] | Mapping[str, Any] | None = None,
    ) -> None:
        if values is None:
            self.cur.execute(arg)
        else:
            self.cur.execute(arg, values)
        self.conn.commit()

    def fetchone(
        self,
        arg: sql.SQL,
        values: Sequence[Any] | Mapping[str, Any] | None = None,
    ) -> Tuple[Any, ...] | None:
        if values is None:
            self.cur.execute(arg)
        else:
            self.cur.execute(arg, values)
        return self.cur.fetchone()

    def fetchall(
        self,
        arg: sql.SQL,
        values: Sequence[Any] | Mapping[str, Any] | None = None,
    ) -> List[Tuple[Any, ...]]:
        if values is None:
            self.cur.execute(arg)
        else:
            self.cur.execute(arg, values)
        return self.cur.fetchall()

    def __del__(self) -> None:
        try:
            if getattr(self, 'conn', None) is not None:
                self.conn.close()
        except Exception:
            pass
