
from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()

class PlaneGameRanking(db.Model):
    __tablename__ = 'plane_game_ranking'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True, comment='自增主键ID')
    player_name = db.Column(db.String(50), nullable=False, comment='玩家姓名')
    score = db.Column(db.Integer, nullable=False, default=0, comment='游戏得分')
    create_time = db.Column(db.DateTime, nullable=False, server_default=db.func.current_timestamp(), comment='记录创建时间')
    ip = db.Column(db.String(45), nullable=True, comment='用户IP')
    browser = db.Column(db.String(256), nullable=True, comment='浏览器信息')

    def to_dict(self):
        return {
            'id': self.id,
            'player_name': self.player_name,
            'score': self.score,
            'create_time': self.create_time.strftime('%Y-%m-%d %H:%M:%S') if self.create_time else None,
            'ip': self.ip,
            'browser': self.browser
        }


class GameStartLog(db.Model):
    __tablename__ = 'game_start_log'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True, comment='自增主键ID')
    ip = db.Column(db.String(45), nullable=True, comment='用户IP')
    browser = db.Column(db.String(256), nullable=True, comment='浏览器信息')
    start_time = db.Column(db.DateTime, nullable=False, server_default=db.func.current_timestamp(), comment='访问时间')

    def to_dict(self):
        return {
            'id': self.id,
            'ip': self.ip,
            'browser': self.browser,
            'start_time': self.start_time.strftime('%Y-%m-%d %H:%M:%S') if self.start_time else None
        }
