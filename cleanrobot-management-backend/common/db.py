import pymysql
from pprint import pprint


class DB:
    def __init__(self, database='03_mall', host='139.159.146.104', port=3306, user='guest', password='123456',
                 cursor=pymysql.cursors.Cursor):
        self.conn = pymysql.connect(
            host=host, port=port,
            user=user, password=password,
            database=database, charset='utf8'
        )
        self.cursor = self.conn.cursor(cursor=cursor)
        self.cursor_type = () if cursor == pymysql.cursors.Cursor else []

    def read(self, sql, args=None):
        try:
            rows = self.cursor.execute(sql, args)
        except Exception as e:
            print(e)
            return 0, self.cursor_type
        else:
            all_data = self.cursor.fetchall()
            # return rows, all_data
            return rows, all_data if all_data else self.cursor_type

    def write(self, sql, args=None):
        try:
            rows = self.cursor.execute(sql, args)
        except Exception as e:
            print(e)
            self.conn.rollback()
            return 0
        else:
            self.conn.commit()
            return rows

    def __del__(self):
        self.cursor.close()
        self.conn.close()


if __name__ == '__main__':
    # row, data = DB('advanced').read('select * from company_news where title = "新闻标题1"')
    # row, data = DB('advanced', cursor=pymysql.cursors.DictCursor).read(
    #     'select * from company_news where title = %s', ['新闻标题1'])
    # print(row)
    # print(data)
    # print(DB('advanced').write('delete from company_news where title = %s', ['新闻标题5']))

    # row, data = DB().read('SELECT id FROM oms_order WHERE member_username=%s', ['Yasuo'])
    # row, data = DB().read('SELECT id, product_id FROM oms_cart_item WHERE product_sku_id=%s', [179])
    # row, data = DB().read('SELECT id FROM ums_member_receive_address WHERE member_id=%s', [135])
    row, data = DB().read('SELECT id FROM oms_order WHERE member_id=%s ORDER BY create_time DESC', [135])
    print(row)
    pprint(data)
    pprint(data[0][0])
    # pprint(data[0][1])
