from flask import current_app as app, render_template, request, send_file
from .models import ExchangeRate
from .services import fetch_rates_from_tcmb, save_rates_to_db, generate_excel_file
from datetime import datetime
from . import db

@app.route('/', methods=['GET', 'POST'])
def index():
    selected_date_str = request.form.get('target_date', datetime.today().strftime('%Y-%m-%d'))
    selected_date = datetime.strptime(selected_date_str, '%Y-%m-%d').date()
    
    db_rates = ExchangeRate.query.filter_by(rate_date=selected_date).all()
    source_info, rates, error = "", [], None

    if db_rates:
        source_info = "Veri Kaynağı: Yerel Veritabanı (Cache Hit)"
        rates = [{'code': r.currency_code, 'name': r.currency_name, 'buying': r.forex_buying, 'selling': r.forex_selling} for r in db_rates]
    else:
        tcmb_rates, err = fetch_rates_from_tcmb(datetime.combine(selected_date, datetime.min.time()))
        if err: error = err
        else:
            source_info = "Veri Kaynağı: TCMB Canlı Servis"
            rates = tcmb_rates
            save_rates_to_db(selected_date, tcmb_rates)

    return render_template('index.html', rates=rates, error=error, selected_date=selected_date_str, source_info=source_info)

@app.route('/download-excel', methods=['POST'])
def download_excel():
    tarih = datetime.strptime(request.form.get('target_date'), '%Y-%m-%d').date()
    db_rates = ExchangeRate.query.filter_by(rate_date=tarih).all()
    if not db_rates: return "Veri bulunamadı", 404
    return send_file(generate_excel_file(db_rates), download_name=f"doviz_{tarih}.xlsx", as_attachment=True)

@app.route('/chart', methods=['GET', 'POST'])
def chart():
    currencies = [c[0] for c in db.session.query(ExchangeRate.currency_code).distinct().all()]
    data, selected_currency = [], 'USD'
    if request.method == 'POST':
        start_date, end_date = request.form.get('start_date'), request.form.get('end_date')
        selected_currency = request.form.get('currency')
        records = ExchangeRate.query.filter(ExchangeRate.currency_code == selected_currency, 
                                            ExchangeRate.rate_date >= start_date, 
                                            ExchangeRate.rate_date <= end_date).order_by(ExchangeRate.rate_date.asc()).all()
        data = [{'date': r.rate_date.strftime('%Y-%m-%d'), 'buying': r.forex_buying, 'selling': r.forex_selling} for r in records]
    return render_template('chart.html', currencies=currencies, data=data, selected_currency=selected_currency)