class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.city = city
        self.street = street
        self.building_number = building_number

    def get_full_address(self):
        return "Building " + str(self.building_number) + ", " + self.street + ", " + self.city


class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        self._tracking_code = tracking_code
        self.description = description
        self.weight = weight
        self._delivery_fee = 1
        self.update_delivery_fee(delivery_fee)
        self.destination = destination

    @property
    def tracking_code(self):
        return self._tracking_code

    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        if value.strip() == "":
            self._description = "No description"
        else:
            self._description = value

    @property
    def weight(self):
        return self._weight

    @weight.setter
    def weight(self, value):
        if value > 0:
            self._weight = value
        else:
            self._weight = 1

    @property
    def delivery_fee(self):
        return self._delivery_fee

    @property
    def estimated_cost(self):
        return self.delivery_fee + self.weight * 5

    def update_delivery_fee(self, new_fee):
        if new_fee > 0:
            self._delivery_fee = new_fee

    def print_shipment(self):
        print("Standard Shipment")
        print("Tracking Code :", self.tracking_code)
        print("Description   :", self.description)
        print("Weight        :", self.weight, "KG")
        print("Delivery Fee  :", self.delivery_fee, "EGP")
        print("Estimated Cost:", self.estimated_cost, "EGP")
        print("Destination   :", self.destination.get_full_address())


class StandardShipment(Shipment):
    pass


class ExpressShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, extra_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)
        self.extra_fee = extra_fee

    @property
    def extra_fee(self):
        return self._extra_fee

    @extra_fee.setter
    def extra_fee(self, value):
        if value >= 0:
            self._extra_fee = value
        else:
            self._extra_fee = 0

    @property
    def estimated_cost(self):
        return self.delivery_fee + self.weight * 5 + self.extra_fee

    def print_shipment(self):
        print("Express Shipment")
        print("Tracking Code :", self.tracking_code)
        print("Description   :", self.description)
        print("Weight        :", self.weight, "KG")
        print("Delivery Fee  :", self.delivery_fee, "EGP")
        print("Extra Fee     :", self.extra_fee, "EGP")
        print("Estimated Cost:", self.estimated_cost, "EGP")
        print("Destination   :", self.destination.get_full_address())


class InternationalShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination,
                 destination_country, customs_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)
        self.destination_country = destination_country
        self.customs_fee = customs_fee

    @property
    def destination_country(self):
        return self._destination_country

    @destination_country.setter
    def destination_country(self, value):
        if value is None or value.strip() == "":
            self._destination_country = "Unknown"
        else:
            self._destination_country = value

    @property
    def customs_fee(self):
        return self._customs_fee

    @customs_fee.setter
    def customs_fee(self, value):
        if value >= 0:
            self._customs_fee = value
        else:
            self._customs_fee = 0

    @property
    def estimated_cost(self):
        return self.delivery_fee + self.weight * 5 + self.customs_fee

    def print_shipment(self):
        print("International Shipment")
        print("Tracking Code :", self.tracking_code)
        print("Description   :", self.description)
        print("Weight        :", self.weight, "KG")
        print("Delivery Fee  :", self.delivery_fee, "EGP")
        print("Country       :", self.destination_country)
        print("Customs Fee   :", self.customs_fee, "EGP")
        print("Estimated Cost:", self.estimated_cost, "EGP")
        print("Destination   :", self.destination.get_full_address())


class DeliveryCenter:
    def __init__(self, center_name):
        self.center_name = center_name
        self.__shipments = [None] * 20

    def __getitem__(self, index):
        if 0 <= index < 20:
            return self.__shipments[index]
        return None

    def __setitem__(self, index, shipment):
        if 0 <= index < 20:
            self.__shipments[index] = shipment

    def add_shipment(self, shipment):
        for i in range(20):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False

    def find_shipment(self, code):
        for s in self.__shipments:
            if s is not None and s.tracking_code == code:
                return s
        return None

    def remove_shipment(self, code):
        for i in range(20):
            if self.__shipments[i] is not None and self.__shipments[i].tracking_code == code:
                self.__shipments[i] = None
                return True
        return False

    def print_all_shipments(self):
        print("========================================")
        print("Delivery Center :", self.center_name)
        print("========================================")
        for s in self.__shipments:
            if s is not None:
                s.print_shipment()
                print("----------------------------------------")


# ---------------- Main ----------------
center = DeliveryCenter(input("Enter Delivery Center Name: "))

print("\nStandard Shipment data:")
code = input("Tracking Code: ")
desc = input("Description: ")
weight = float(input("Weight: "))
fee = float(input("Delivery Fee: "))
addr = DeliveryAddress(input("City: "), input("Street: "), int(input("Building Number: ")))
standard = StandardShipment(code, desc, weight, fee, addr)

print("\nExpress Shipment data:")
code = input("Tracking Code: ")
desc = input("Description: ")
weight = float(input("Weight: "))
fee = float(input("Delivery Fee: "))
addr = DeliveryAddress(input("City: "), input("Street: "), int(input("Building Number: ")))
extra = float(input("Extra Fee: "))
express = ExpressShipment(code, desc, weight, fee, addr, extra)

print("\nInternational Shipment data:")
code = input("Tracking Code: ")
desc = input("Description: ")
weight = float(input("Weight: "))
fee = float(input("Delivery Fee: "))
addr = DeliveryAddress(input("City: "), input("Street: "), int(input("Building Number: ")))
country = input("Destination Country: ")
customs = float(input("Customs Fee: "))
international = InternationalShipment(code, desc, weight, fee, addr, country, customs)

for s in [standard, express, international]:
    if center.add_shipment(s):
        print("Shipment Added Successfully.")

print()
center.print_all_shipments()

code = input("\nEnter tracking code to search: ")
found = center.find_shipment(code)
if found is not None:
    found.print_shipment()
else:
    print("Shipment not found")

code = input("\nEnter tracking code to remove: ")
if center.remove_shipment(code):
    print("Shipment removed.")
else:
    print("Shipment not found")

print("\nRemaining shipments:")
center.print_all_shipments()
