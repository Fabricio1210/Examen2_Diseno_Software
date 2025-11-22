# Explicación de Patrones de Diseño Aplicados

## Ejercicio 1

###  Problema Original

El codigo original tenia todo mezclado en una sola clase: validacion de pedidos, lógica de notificaciones (email, SMS, push), y guardado de historial. Si querías agregar WhatsApp, tenías que modificar el código existente y agregar más if/elif. Basicamente, un desastre para mantener.

---

### Patrones Aplicados

#### 1. **Factory Method Pattern**

**¿Por qué lo usé?**

Necesitaba una forma de crear diferentes tipos de notificaciones sin que el código principal supiera los detalles de cada una. El Factory Method me permite delegar la creación de objetos a subclases específicas.

**¿Cómo funciona?**

Tengo una clase base NotificationCreator que define el método abstracto create_notification(). Cada tipo de notificación tiene su propio creator:
- EmailNotificationCreator crea instancias de EmailNotification
- SMSNotificationCreator crea instancias de SMSNotification
- PushNotificationCreator crea instancias de PushNotification

---

#### 2. **Strategy Pattern**

**¿Por qué lo usé?**

Cada canal de notificación (email, SMS, push) tiene su propia forma de enviar mensajes. Strategy me permite encapsular estos algoritmos diferentes y hacerlos intercambiables.

**¿Cómo funciona?**

Todas las notificaciones implementan la misma interfaz Notification con un método send(). El sistema no necesita saber si está enviando un email o un SMS, simplemente llama a send() y cada estrategia hace lo suyo.

## Ejercicio 2

### Problema Original

El codigo tenia un metodo gigante generate_report() con multiples if/elif anidados para tipos de reporte, formatos y métodos de entrega.

---

### Patrones Aplicados

#### 1. **Facade Pattern** 

**¿Por qué lo usé?**

Este es el patron principal. El sistema de reportes es complejo (generators, formatters, delivery methods, factories, processors), pero el usuario solo necesita una interfaz simple.

**¿Cómo funciona?**

ReportSyste actua como fachada. Internamente coordina todos los componentes (factories, strategies, processors), pero hacia afuera solo expone un método sencillo:

---

#### 2. **Template Method Pattern**

**¿Por qué lo usé?**

Todos los reportes (ventas, inventario, financiero) comparten la misma estructura: encabezado, cuerpo, pie de pagina. Solo el contenido del cuerpo cambia segun el tipo.

**¿Cómo funciona?**

ReportGenerator define el metodo generate() que es el template:
1. Crear encabezado
2. Crear cuerpo (diferente para cada tipo) 
abstracto
3. Crear pie de página

---

#### 3. **Strategy Pattern - Formatters**

**¿Por qué lo usé?**

Un reporte puede generarse en PDF, Excel o HTML. Cada formato requiere un algoritmo diferente de conversión.

**¿Cómo funciona?**

Tengo una interfaz y tres implementaciones: PDFFormatter, ExcelFormatter, HTMLFormatter. Cada una sabe cómo formatear el contenido del reporte a su formato especifico.

---

#### 4. **Strategy Pattern - Delivery Methods**

**¿Por qué lo usé?**

Similar a los formatters, pero para la entrega. Un reporte puede enviarse por email, publicarse para descarga, o subirse a la nube.

**¿Cómo funciona?**

Interfaz DeliveryMethod con tres implementaciones: EmailDelivery, DownloadDelivery, CloudDelivery. Cada una maneja su canal de entrega de forma independiente.

---
