def get_winners_count(self, prize_id):
    conn = sqlite3.connect(self.database)
    with conn:
        cur = conn.cursor()
        cur.execute('SELECT COUNT(*) FROM winners WHERE prize_id = ?', (prize_id, ))
        return cur.fetchall()[0][0]


def get_rating(self):
    conn = sqlite3.connect(self.database)
    with conn:
        cur = conn.cursor()
        cur.execute('''
        SELECT users.user_name, COUNT(winners.prize_id) as count_prize FROM winners
        INNER JOIN users ON users.user_id = winners.user_id
        GROUP BY winners.user_id
        ORDER BY count_prize DESC
        LIMIT 10
        ''')
        return cur.fetchall()
