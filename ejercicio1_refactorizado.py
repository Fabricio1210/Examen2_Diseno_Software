from abc import ABC, abstractmethod
from datetime import datetime
import json

class Notification(ABC):
    @abstractmethod
    def send(self, order: dict) -> dict:
        pass

class EmailNotification(Notification):

    def send(self, order):
        customer = order["customer"]
        order_id = order["order_id"]
        total = order["total"]

        message = f"Estimado {customer['name']}, su pedido #{order_id} por ${total} ha sido confirmado."

        print(f"📧 EMAIL enviado a {customer['email']}")
        print(f"   Asunto: Confirmación de Pedido #{order_id}")
        print(f"   Mensaje: {message}\n")

        return {
            "type": "email",
            "to": customer["email"],
            "message": message,
            "timestamp": datetime.now().isoformat()
        }

class SMSNotification(Notification):

    def send(self, order):
        customer = order["customer"]
        order_id = order["order_id"]
        total = order["total"]

        message = f"Pedido #{order_id} confirmado. Total: ${total}. Gracias por su compra!"

        print(f"📱 SMS enviado a {customer['phone']}")
        print(f"   Mensaje: {message}\n")

        return {
            "type": "sms",
            "to": customer["phone"],
            "message": message,
            "timestamp": datetime.now().isoformat()
        }

class PushNotification(Notification):

    def send(self, order):
        customer = order["customer"]
        order_id = order["order_id"]
        total = order["total"]

        message = f"¡Pedido confirmado! #{order_id} - ${total}"

        print(f"🔔 PUSH enviada al dispositivo {customer['device_id']}")
        print(f"   Mensaje: {message}\n")

        return {
            "type": "push",
            "to": customer["device_id"],
            "message": message,
            "timestamp": datetime.now().isoformat()
        }

class NotificationCreator(ABC):

    @abstractmethod
    def create_notification(self) -> Notification:
        pass

    def send_notification(self, order: dict) -> dict:
        notification = self.create_notification()
        return notification.send(order)

class EmailNotificationCreator(NotificationCreator):
    def create_notification(self):
        return EmailNotification()

class SMSNotificationCreator(NotificationCreator):
    def create_notification(self):
        return SMSNotification()

class PushNotificationCreator(NotificationCreator):
    def create_notification(self):
        return PushNotification()


class NotificationHistory:
    def __init__(self):
        self.entries = []

    def add(self, entry):
        self.entries.append(entry)

    def get_all(self):
        return self.entries

class OrderNotificationSystem:
    def __init__(self):
        self.history = NotificationHistory()
        self.creators = {
            "email": EmailNotificationCreator(),
            "sms": SMSNotificationCreator(),
            "push": PushNotificationCreator()
        }

    def process_order(self, order, notification_types):

        print(f"\n{'='*50}")
        print(f"Procesando pedido #{order['order_id']}")
        print(f"Cliente: {order['customer']['name']}")
        print(f"Total: ${order['total']}")
        print(f"{'='*50}\n")

        for notif_type in notification_types:
            creator = self.creators.get(notif_type)

            if not creator:
                raise ValueError(f"Tipo de notificación desconocido: {notif_type}")

            result = creator.send_notification(order)
            self.history.add(result)

    def get_notification_history(self):
        return self.history.get_all()


if __name__ == "__main__":
    system = OrderNotificationSystem()

    order1 = {
        "order_id": "ORD-001",
        "customer": {
            "name": "Ana García",
            "email": "ana@email.com",
            "phone": "+34-600-123-456",
            "device_id": "DEVICE-ABC"
        },
        "total": 150.50
    }

    system.process_order(order1, ["email", "sms", "push"])

    order2 = {
        "order_id": "ORD-002",
        "customer": {
            "name": "Carlos Ruiz",
            "email": "carlos@email.com",
            "phone": "+34-600-789-012",
            "device_id": "DEVICE-XYZ"
        },
        "total": 75.00
    }

    system.process_order(order2, ["email"])

    print("\n" + "="*50)
    print("HISTORIAL DE NOTIFICACIONES")
    print("="*50)
    print(json.dumps(system.get_notification_history(), indent=2, ensure_ascii=False))