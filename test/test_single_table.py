import unittest

from pyrdb import RDB


TABLE = "agency_cd\tsite_no\tflow\n5s\t15s\t14n\nUSGS\t08025360\t364\n"
SITE_TABLE = "# Data provided for site 08025360\n" + TABLE


class RDBDataTests(unittest.TestCase):
    def test_single_named_table(self):
        rdb = RDB(SITE_TABLE)
        self.assertIs(rdb.data, rdb["08025360"].frame)
        self.assertEqual(rdb.data["flow"].iloc[0], 364)
        self.assertEqual(rdb.keys(), ["08025360"])

    def test_multiple_named_tables_do_not_pick_a_site(self):
        rdb = RDB(SITE_TABLE + SITE_TABLE.replace("08025360", "02339495"))
        self.assertEqual(len(rdb), 2)
        self.assertIsNone(rdb.data)

    def test_unnamed_table_takes_precedence(self):
        rdb = RDB(TABLE + SITE_TABLE)
        self.assertIs(rdb.data, rdb.get("Default").frame)

    def test_unnamed_table(self):
        self.assertIsNotNone(RDB(TABLE).data)

    def test_no_tables(self):
        self.assertIsNone(RDB("").data)
