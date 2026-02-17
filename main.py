from dataclasses import dataclass
from inspect import cleandoc


@dataclass
class Client:
    id: int
    name: str
    age: int
    email: str
    isWalkIn: bool = False


class HotelManager:
    def __init__(self):
        self.rooms: list[Client] = []
        self.restaurant_reservations: list[Client] = []

    def add_client(self, client: Client):
        self.rooms.append(client)
        print(f"Room reservation for client {client.name} added")

    def remove_client(self, client: Client):
        if client in self.rooms:
            self.rooms.remove(client)
            print(f"Room reservation for client {client.name} removed")

    def add_reservation(self, client: Client):
        total = len(self.restaurant_reservations)

        # Obtener clientes que son WalkIn
        walkInClients = 0
        for c in self.restaurant_reservations:
            if c.isWalkIn:
                walkInClients += 1

        # Obtener clientes regulares
        regularClients = total - walkInClients

        if client.isWalkIn:
            if total < 6 and walkInClients < 2:
                # imprimir solo nombre por estética
                print(f"Adding walk-in reservation for client: {client.name}")
                self.restaurant_reservations.append(client)
            else:
                print(
                    f"No available slots for walk-in reservations for client: {client.name}"
                )

        else:
            if total < 6 and regularClients < 4:
                print(f"Adding reservation for client: {client.name}")
                self.restaurant_reservations.append(client)
            else:
                print(f"No available slots for reservations for client: {client.name}")

        return self.restaurant_reservations


def main():
    print("Hello from py-hotel-example!")

    hotel_manager = HotelManager()

    # Crear clientes
    client1 = Client(
        id=1, name="John Doe", age=30, email="john.doe@example.com", isWalkIn=False
    )

    client2 = Client(
        id=2, name="Jane Smith", age=25, email="jane.smith@example.com", isWalkIn=False
    )

    client3 = Client(
        id=3,
        name="Bob Johnson",
        age=40,
        email="bob.johnson@example.com",
        isWalkIn=False,
    )

    client4 = Client(
        id=4,
        name="Alice Brown",
        age=35,
        email="alice.brown@example.com",
        isWalkIn=False,
    )

    client5 = Client(
        id=5,
        name="Charlie Davis",
        age=28,
        email="charlie.davis@example.com",
        isWalkIn=False,
    )

    client6 = Client(
        id=6, name="Eve Wilson", age=22, email="eve.wilson@example.com", isWalkIn=True
    )

    client7 = Client(
        id=7,
        name="Frank Miller",
        age=45,
        email="frank.miller@example.com",
        isWalkIn=True,
    )

    client8 = Client(
        id=8, name="Grace Lee", age=32, email="grace.lee@example.com", isWalkIn=True
    )

    # Agregar clientes 1, 2, 3, 4 y 5  al hotel
    hotel_manager.add_client(client1)
    hotel_manager.add_client(client2)
    hotel_manager.add_client(client3)
    hotel_manager.add_client(client4)
    hotel_manager.add_client(client5)

    # Mostrar clientes actuales
    print()
    print(f"Current clients in the hotel:")

    # por estética,solo imprimir nombre, edad y correo.
    for client in hotel_manager.rooms:
        print(f"{client.name}, {client.age}, {client.email}")

    # Remover cliente
    print()
    hotel_manager.remove_client(client1)

    # Mostrar clientes después de remover uno
    print()
    print(f"Clients after removing one:")

    # por estética,solo imprimir nombre, edad y correo.
    for client in hotel_manager.rooms:
        print(f"{client.name}, {client.age}, {client.email}")

    # Probar agregar una reservación de restaurante
    print()
    hotel_manager.add_reservation(client1)  # Regular 1
    hotel_manager.add_reservation(client2)  # Regular 2
    hotel_manager.add_reservation(client3)  # Regular 3
    hotel_manager.add_reservation(client4)  # Regular 4
    hotel_manager.add_reservation(client6)  # Walk-in 1
    hotel_manager.add_reservation(client7)  # Walk-in 2
    hotel_manager.add_reservation(client5)  # Regular 5 - RECHAZADO (ya hay 4 regulares)
    hotel_manager.add_reservation(client8)  # Walk-in 3 - RECHAZADO (ya hay 2 walk-ins)


if __name__ == "__main__":
    main()
