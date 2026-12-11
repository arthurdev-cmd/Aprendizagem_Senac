# Importa recursos para definir a classe abstrata de notificações.
from abc import ABC, abstractmethod


# Define a operação comum a todos os canais de notificação.
class Notificacao(ABC):
    # Obriga cada canal concreto a implementar o envio da notificação.
    @abstractmethod
    def enviar(self):
        pass


# Implementa o envio de uma notificação por e-mail.
class NotificacaoEmail(Notificacao):
    def enviar(self):
        return "Notificação enviada por E-mail."


# Implementa o envio de uma notificação por SMS.
class NotificacaoSMS(Notificacao):
    def enviar(self):
        return "Notificação enviada por SMS."


# Implementa o envio de uma notificação push.
class NotificacaoPush(Notificacao):
    def enviar(self):
        return "Notificação enviada por Push."


# Instancia cada canal, envia a notificação e imprime as mensagens retornadas.
print(NotificacaoEmail().enviar())
print(NotificacaoSMS().enviar())
print(NotificacaoPush().enviar())