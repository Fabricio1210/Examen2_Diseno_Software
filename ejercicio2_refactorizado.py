from abc import ABC, abstractmethod
from datetime import datetime
import json

class ReportTemplate(ABC):
    def generate(self, data):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.timestamp = timestamp
        content = ""
        content += self.create_header()
        content += f"Fecha de generación: {timestamp}\n\n"
        content += self.create_body(data)
        content += self.create_footer()
        return content

    @abstractmethod
    def create_header(self): pass

    @abstractmethod
    def create_body(self, data): pass

    @abstractmethod
    def create_footer(self): pass

class SalesReport(ReportTemplate):
    def create_header(self):
        return "="*60 + "\n" + "           REPORTE DE VENTAS\n" + "="*60 + "\n"

    def create_body(self, data):
        total_sales = sum(item['amount'] for item in data['sales'])
        text = (
            f"Total de ventas: ${total_sales:.2f}\n"
            f"Número de transacciones: {len(data['sales'])}\n"
            f"Periodo: {data['period']}\n\n"
            "Detalle de ventas:\n" +
            "-"*60 + "\n"
        )
        for sale in data['sales']:
            text += f"  • Producto: {sale['product']} - ${sale['amount']:.2f}\n"
        return text

    def create_footer(self):
        return "\n" + "="*60 + "\n"

class InventoryReport(ReportTemplate):
    def create_header(self):
        return "="*60 + "\n" + "           REPORTE DE INVENTARIO\n" + "="*60 + "\n"

    def create_body(self, data):
        total_items = sum(item['quantity'] for item in data['items'])
        categories = len(set(item['category'] for item in data['items']))
        text = (
            f"Total de productos: {total_items}\n"
            f"Categorías: {categories}\n\n"
            "Inventario actual:\n" +
            "-"*60 + "\n"
        )
        for item in data['items']:
            text += f"  • {item['name']} ({item['category']}): {item['quantity']} unidades\n"
        return text

    def create_footer(self):
        return "\n" + "="*60 + "\n"

class FinancialReport(ReportTemplate):
    def create_header(self):
        return "="*60 + "\n" + "           REPORTE FINANCIERO\n" + "="*60 + "\n"

    def create_body(self, data):
        balance = data['income'] - data['expenses']
        return (
            f"Ingresos: ${data['income']:.2f}\n"
            f"Gastos: ${data['expenses']:.2f}\n"
            f"Balance: ${balance:.2f}\n"
        )

    def create_footer(self):
        return "\n" + "="*60 + "\n"

class FormatStrategy(ABC):
    @abstractmethod
    def format(self, content): pass

class PDFFormat(FormatStrategy):
    def format(self, content):
        print("📄 Generando reporte en formato PDF...")
        return f"[PDF FORMAT]\n{content}\n[END PDF]"

class ExcelFormat(FormatStrategy):
    def format(self, content):
        print("📊 Generando reporte en formato Excel...")
        return f"[EXCEL FORMAT]\n{content}\n[END EXCEL]"

class HTMLFormat(FormatStrategy):
    def format(self, content):
        print("🌐 Generando reporte en formato HTML...")
        return f"<html><body><pre>{content}</pre></body></html>"

class DeliveryStrategy(ABC):
    @abstractmethod
    def deliver(self, report_type, output_format): pass

class EmailDelivery(DeliveryStrategy):
    def deliver(self, report_type, output_format):
        print("📧 Enviando reporte por email...")
        print("   Destinatario: admin@company.com")

class DownloadDelivery(DeliveryStrategy):
    def deliver(self, report_type, output_format):
        filename = f"report_{report_type}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.{output_format}"
        print(f"💾 Reporte disponible para descarga: {filename}")

class CloudDelivery(DeliveryStrategy):
    def deliver(self, report_type, output_format):
        print("☁️  Subiendo reporte a la nube...")
        print(f"   URL: https://cloud.company.com/reports/{report_type}")

class ReportSystem:
    def __init__(self):
        self.reports_generated = []

    def generate_report(self, report_type, data, output_format, delivery_method):
        print("\n===== GENERANDO REPORTE =====")
        report_classes = {
            'sales': SalesReport(),
            'inventory': InventoryReport(),
            'financial': FinancialReport()
        }
        report = report_classes[report_type]
        content = report.generate(data)

        format_strategies = {
            'pdf': PDFFormat(),
            'excel': ExcelFormat(),
            'html': HTMLFormat()
        }
        formatter = format_strategies[output_format]
        formatted_content = formatter.format(content)

        delivery_strategies = {
            'email': EmailDelivery(),
            'download': DownloadDelivery(),
            'cloud': CloudDelivery()
        }
        delivery = delivery_strategies[delivery_method]
        delivery.deliver(report_type, output_format)

        self.reports_generated.append({
            'type': report_type,
            'format': output_format,
            'delivery': delivery_method,
            'timestamp': report.timestamp
        })

        print("\n✅ Reporte generado exitosamente\n")
        print(formatted_content)
        print("\n" + "="*60 + "\n")

        return formatted_content

    def get_report_history(self):
        return self.reports_generated


if __name__ == "__main__":
    system = ReportSystem()

    sales_data = {
        'period': 'Enero 2024',
        'sales': [
            {'product': 'Laptop HP', 'amount': 899.99},
            {'product': 'Mouse Logitech', 'amount': 25.50},
            {'product': 'Teclado Mecánico', 'amount': 120.00},
            {'product': 'Monitor LG 24"', 'amount': 199.99}
        ]
    }

    system.generate_report('sales', sales_data, 'pdf', 'email')

    inventory_data = {
        'items': [
            {'name': 'Laptop HP', 'category': 'Computadoras', 'quantity': 15},
            {'name': 'Mouse Logitech', 'category': 'Accesorios', 'quantity': 50},
            {'name': 'Teclado Mecánico', 'category': 'Accesorios', 'quantity': 30},
            {'name': 'Monitor LG', 'category': 'Pantallas', 'quantity': 20}
        ]
    }

    system.generate_report('inventory', inventory_data, 'excel', 'download')

    financial_data = {'income': 50000.00, 'expenses': 32000.00}
    system.generate_report('financial', financial_data, 'html', 'cloud')

    print("\nHISTORIAL DE REPORTES GENERADOS:")
    print(json.dumps(system.get_report_history(), indent=2))
