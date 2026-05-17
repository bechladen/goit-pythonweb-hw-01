from __future__ import annotations

import logging
from abc import ABC, abstractmethod


class Vehicle(ABC):
    def __init__(self, make: str, model: str, region_spec: str) -> None:
        self.make = make
        self.model = model
        self.region_spec = region_spec

    @abstractmethod
    def start_engine(self) -> None:
        raise NotImplementedError()

    def display_name(self) -> str:
        return f"{self.make} {self.model} ({self.region_spec})"


class Car(Vehicle):
    def start_engine(self) -> None:
        logging.info("%s: Двигун запущено", self.display_name())


class Motorcycle(Vehicle):
    def start_engine(self) -> None:
        logging.info("%s: Мотор заведено", self.display_name())


class VehicleFactory(ABC):
    @abstractmethod
    def create_car(self, make: str, model: str) -> Car:
        raise NotImplementedError

    @abstractmethod
    def create_motorcycle(self, make: str, model: str) -> Motorcycle:
        raise NotImplementedError


class USVehicleFactory(VehicleFactory):
    _REGION_SPEC = "US Spec"

    def create_car(self, make: str, model: str) -> Car:
        return Car(make, model, self._REGION_SPEC)

    def create_motorcycle(self, make: str, model: str) -> Motorcycle:
        return Motorcycle(make, model, self._REGION_SPEC)


class EUVehicleFactory(VehicleFactory):
    _REGION_SPEC = "EU Spec"

    def create_car(self, make: str, model: str) -> Car:
        return Car(make, model, self._REGION_SPEC)

    def create_motorcycle(self, make: str, model: str) -> Motorcycle:
        return Motorcycle(make, model, self._REGION_SPEC)


def main() -> None:
    us_factory = USVehicleFactory()
    eu_factory = EUVehicleFactory()

    vehicle1 = us_factory.create_car("Ford", "Mustang")
    vehicle1.start_engine()

    vehicle2 = eu_factory.create_motorcycle("Harley-Davidson", "Sportster")
    vehicle2.start_engine()


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s:%(message)s")
    main()
