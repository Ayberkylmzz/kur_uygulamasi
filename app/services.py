import requests
import xml.etree.ElementTree as ET
import pandas as pd
import io
from datetime import datetime
from .models import ExchangeRate
from . import db

def fetch_rates_from_tcmb(date_obj):
    today = datetime.today().date()
    url = "https://www.tcmb.gov.tr/kurlar/today.xml" if date_obj.date() == today else \
          f"https://www.tcmb.gov.tr/kurlar/{date_obj.strftime('%Y%m')}/{date_obj.strftime('%d%m%Y')}.xml"
    
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 404: return None, "Veri bulunamadı."
        root = ET.fromstring(response.content)
        rates = []
        for currency in root.findall('Currency'):
            code = currency.get('CurrencyCode')
            if not code or code == 'XDR': continue
            name = currency.find('Isim').text.strip()
            buying = currency.find('ForexBuying').text
            selling = currency.find('ForexSelling').text
            rates.append({'code': code, 'name': name, 'buying': float(buying), 'selling': float(selling)})
        return rates, None
    except Exception as e:
        return None, str(e)

def save_rates_to_db(selected_date, rates):
    try:
        for rate in rates:
            new_rate = ExchangeRate(rate_date=selected_date, currency_code=rate['code'], 
                                    currency_name=rate['name'], forex_buying=rate['buying'], 
                                    forex_selling=rate['selling'])
            db.session.add(new_rate)
        db.session.commit()
    except:
        db.session.rollback()

def generate_excel_file(db_rates):
    data = [{'Kod': r.currency_code, 'İsim': r.currency_name, 'Alış': r.forex_buying, 'Satış': r.forex_selling} for r in db_rates]
    df = pd.DataFrame(data)
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='DovizKuru')
    output.seek(0)
    return output