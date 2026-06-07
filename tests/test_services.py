import unittest
from unittest.mock import patch, Mock
from app.services import fetch_rates_from_tcmb
from datetime import datetime

class TestTCMBServices(unittest.TestCase):

    @patch('app.services.requests.get')
    def test_successful_xml_parsing(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.content = b'''<?xml version="1.0" encoding="UTF-8"?>
        <Tarih_Date>
            <Currency Kod="USD" CurrencyCode="USD">
                <Isim>US DOLLAR</Isim>
                <ForexBuying>32.1500</ForexBuying>
                <ForexSelling>32.2000</ForexSelling>
            </Currency>
        </Tarih_Date>'''
        mock_get.return_value = mock_response

        test_date = datetime(2026, 6, 5) 
        rates, error = fetch_rates_from_tcmb(test_date)

        self.assertIsNone(error)
        self.assertEqual(len(rates), 1)
        self.assertEqual(rates[0]['code'], 'USD')
        self.assertEqual(rates[0]['buying'], 32.1500)

    @patch('app.services.requests.get')
    def test_weekend_holiday_handling(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 404
        mock_get.return_value = mock_response
        
        test_date = datetime(2026, 6, 6) 
        rates, error = fetch_rates_from_tcmb(test_date)
        
        self.assertIsNotNone(error)
        self.assertIsNone(rates)
        self.assertIn("bulunamadı", error)

if __name__ == '__main__':
    unittest.main()