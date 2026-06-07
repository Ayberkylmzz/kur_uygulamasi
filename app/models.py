from . import db
from datetime import datetime

class ExchangeRate(db.Model):
    __tablename__ = 'exchange_rates'
    
    id = db.Column(db.Integer, primary_key=True)
    rate_date = db.Column(db.Date, nullable=False, index=True)
    currency_code = db.Column(db.String(10), nullable=False)
    currency_name = db.Column(db.String(100), nullable=False)
    forex_buying = db.Column(db.Float, nullable=False)
    forex_selling = db.Column(db.Float, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    __table_args__ = (
        db.UniqueConstraint('rate_date', 'currency_code', name='_date_currency_uc'),
    )

    def __repr__(self):
        return f"<ExchangeRate {self.rate_date} - {self.currency_code}>"