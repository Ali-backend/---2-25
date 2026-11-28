from abc import ABC, abstractmethod


# Задание 1
class Spacecraft(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def launch(self):
        pass

    @abstractmethod
    def mission_description(self):
        pass

    @abstractmethod
    def fuel_consumption(self, distance_km):
        pass

    def describe(self):
        return f"{self.__class__.__name__:12s} | {self.name:12s} | {self.mission_description()}"


class Satellite(Spacecraft):
    def __init__(self, name, orbit_km, period_min, purpose):
        super().__init__(name)
        self.orbit_km = orbit_km
        self.period_min = period_min
        self.purpose = purpose

    def launch(self):
        return f"Спутник {self.name} выведен на орбиту {self.orbit_km} км"

    def mission_description(self):
        return f"{self.purpose}, орбита {self.orbit_km} км, период {self.period_min} мин"

    def fuel_consumption(self, distance_km):
        return distance_km * 0.05 + self.orbit_km * 0.01


class SpaceStation(Spacecraft):
    def __init__(self, name, crew, modules, lifetime_years, experiments):
        super().__init__(name)
        self.crew = crew
        self.modules = modules
        self.lifetime_years = lifetime_years
        self.experiments = experiments

    def launch(self):
        return f"Станция {self.name} запущена, модулей: {self.modules}"

    def mission_description(self):
        return (f"экипаж {self.crew}, модулей {self.modules}, "
                f"экспериментов {len(self.experiments)}, срок {self.lifetime_years} лет")

    def fuel_consumption(self, distance_km):
        return distance_km * 0.2 + self.modules * 5 + self.crew * 2


class Rover(Spacecraft):
    def __init__(self, name, planet, speed_kmh, energy, traveled_km):
        super().__init__(name)
        self.planet = planet
        self.speed_kmh = speed_kmh
        self.energy = energy
        self.traveled_km = traveled_km

    def launch(self):
        return f"Ровер {self.name} доставлен на планету {self.planet}"

    def mission_description(self):
        return (f"{self.planet}, {self.speed_kmh} км/ч, энергия: {self.energy}, "
                f"пройдено {self.traveled_km} км")

    def fuel_consumption(self, distance_km):
        return 0.0 if self.energy == "солнечный" else distance_km * 0.1


class Probe(Spacecraft):
    def __init__(self, name, target, distance_mln_km, active):
        super().__init__(name)
        self.target = target
        self.distance_mln_km = distance_mln_km
        self.active = active

    def launch(self):
        return f"Зонд {self.name} отправлен к цели: {self.target}"

    def mission_description(self):
        state = "активна" if self.active else "неактивна"
        return f"цель: {self.target}, {self.distance_mln_km} млн км, {state}"

    def fuel_consumption(self, distance_km):
        return distance_km * 0.01 + self.distance_mln_km * 0.5


def task1():
    fleet = [
        Satellite("Метеор-М", 800, 101, "метео"),
        Satellite("Навстар", 20200, 718, "навигация"),
        SpaceStation("МКС", 7, 16, 30, ["биология", "физика", "медицина"]),
        Rover("Персеверанс", "Марс", 0.15, "ядерный", 28),
        Rover("Юйту", "Луна", 0.2, "солнечный", 114),
        Probe("Вояджер-1", "межзвёздная среда", 24000, True),
        Probe("Розетта", "комета", 500, False),
    ]
    for c in fleet:
        print(c.launch())
    print()
    for c in fleet:
        print(c.describe())
    d = 1000
    print(f"\nРасход топлива на {d} км:")
    for c in sorted(fleet, key=lambda c: c.fuel_consumption(d)):
        print(f"  {c.name:12s} {c.fuel_consumption(d):10.2f}")
    print("Максимум:", max(fleet, key=lambda c: c.fuel_consumption(d)).name)
    print("Минимум:", min(fleet, key=lambda c: c.fuel_consumption(d)).name)


print("=== Задание 1 ===")
task1()


# Задание 2
class MedicalWorker(ABC):
    def __init__(self, name, department):
        self.name = name
        self.department = department

    @abstractmethod
    def treat(self, patient):
        pass

    @abstractmethod
    def prescribe(self):
        pass

    @abstractmethod
    def calculate_workload(self):
        pass

    def describe(self):
        return (f"{self.__class__.__name__:11s} | {self.name:10s} | {self.department:12s} | "
                f"нагрузка: {self.calculate_workload():6.1f}")


class Therapist(MedicalWorker):
    def __init__(self, name, department, specialization, visits_per_day, experience):
        super().__init__(name, department)
        self.specialization = specialization
        self.visits_per_day = visits_per_day
        self.experience = experience

    def treat(self, patient):
        return f"Терапевт {self.name} принял пациента {patient}"

    def prescribe(self):
        return "Назначены анализы и курс лекарств"

    def calculate_workload(self):
        return self.visits_per_day * 4.0


class Surgeon(MedicalWorker):
    def __init__(self, name, department, specialization, operations_per_month, category):
        super().__init__(name, department)
        self.specialization = specialization
        self.operations_per_month = operations_per_month
        self.category = category

    def treat(self, patient):
        return f"Хирург {self.name} оперирует пациента {patient}"

    def prescribe(self):
        return "Назначен послеоперационный режим"

    def calculate_workload(self):
        bonus = 1.2 if self.category == "высшая" else 1.0
        return self.operations_per_month * 3.5 * bonus


class Nurse(MedicalWorker):
    def __init__(self, name, department, shift, patients):
        super().__init__(name, department)
        self.shift = shift
        self.patients = patients

    def treat(self, patient):
        return f"Медсестра {self.name} выполнила процедуры пациенту {patient}"

    def prescribe(self):
        return "Назначений не делает, выполняет назначения врача"

    def calculate_workload(self):
        k = {"дневная": 1.0, "ночная": 1.3, "суточная": 1.8}[self.shift]
        return self.patients * 5.0 * k


class Pharmacist(MedicalWorker):
    def __init__(self, name, department, shift, controlled_drugs):
        super().__init__(name, department)
        self.shift = shift
        self.controlled_drugs = controlled_drugs

    def treat(self, patient):
        return f"Фармацевт {self.name} выдал препараты пациенту {patient}"

    def prescribe(self):
        return "Рекомендованы безрецептурные аналоги"

    def calculate_workload(self):
        k = 1.5 if self.shift == "суточная" else 1.0
        return 20 + len(self.controlled_drugs) * 4.0 * k


def task2():
    staff = [
        Therapist("Иванова", "Терапия", "общая", 18, 12),
        Therapist("Сыдыков", "Терапия", "кардиология", 14, 8),
        Surgeon("Орлов", "Хирургия", "травматология", 10, "высшая"),
        Surgeon("Асанов", "Хирургия", "общая", 8, "первая"),
        Nurse("Петрова", "Терапия", "дневная", 12),
        Nurse("Кадырова", "Хирургия", "ночная", 9),
        Pharmacist("Нурлан", "Аптека", "дневная", ["морфин", "кодеин"]),
    ]
    for w in staff:
        print(w.describe())
    print()
    print(staff[0].treat("Алиев"))
    print(staff[2].treat("Беков"))
    print(staff[4].treat("Усупов"))
    print(staff[6].treat("Омуров"))
    for w in staff:
        print(f"{w.name}: {w.prescribe()}")
    avg = sum(w.calculate_workload() for w in staff) / len(staff)
    print(f"\nСредняя нагрузка: {avg:.1f}")
    deps = {}
    for w in staff:
        deps.setdefault(w.department, []).append(w.calculate_workload())
    print("Сводка по отделениям:")
    for dep, loads in deps.items():
        print(f"  {dep:10s} сотрудников: {len(loads)}, средняя нагрузка: {sum(loads) / len(loads):.1f}")


print("\n=== Задание 2 ===")
task2()


# Задание 3
class Beverage(ABC):
    @abstractmethod
    def description(self):
        pass

    @abstractmethod
    def calories(self):
        pass

    @abstractmethod
    def price(self):
        pass

    def line(self):
        return f"{self.description():52s} | {self.calories():5.0f} ккал | {self.price():6.1f} сом"


class Coffee(Beverage):
    def __init__(self, kind, volume_ml, milk, sugar):
        self.kind = kind
        self.volume_ml = volume_ml
        self.milk = milk
        self.sugar = sugar

    def description(self):
        milk = "с молоком" if self.milk else "без молока"
        return f"Кофе {self.kind} {self.volume_ml} мл, {milk}, сахар: {self.sugar}"

    def calories(self):
        return 5 + (self.volume_ml * 0.4 if self.milk else 0) + self.sugar * 16

    def price(self):
        return 60 + self.volume_ml * 0.2 + (15 if self.milk else 0)


class Tea(Beverage):
    def __init__(self, kind, volume_ml, additives):
        self.kind = kind
        self.volume_ml = volume_ml
        self.additives = additives

    def description(self):
        return f"Чай {self.kind} {self.volume_ml} мл, добавки: {', '.join(self.additives) or 'нет'}"

    def calories(self):
        return 2 + len(self.additives) * 20

    def price(self):
        return 40 + self.volume_ml * 0.1 + len(self.additives) * 10


class Juice(Beverage):
    def __init__(self, fruit, volume_ml, natural, concentration):
        self.fruit = fruit
        self.volume_ml = volume_ml
        self.natural = natural
        self.concentration = concentration

    def description(self):
        kind = "натуральный" if self.natural else "нектар"
        return f"Сок {self.fruit} {self.volume_ml} мл, {kind}, {self.concentration}%"

    def calories(self):
        return self.volume_ml * 0.45 * self.concentration / 100

    def price(self):
        return 50 + self.volume_ml * 0.15 + (20 if self.natural else 0)


class Smoothie(Beverage):
    def __init__(self, ingredients, volume_ml, kind):
        self.ingredients = ingredients
        self.volume_ml = volume_ml
        self.kind = kind

    def description(self):
        return f"Смузи {self.kind} {self.volume_ml} мл: {', '.join(self.ingredients)}"

    def calories(self):
        base = {"фруктовый": 0.6, "овощной": 0.3, "протеиновый": 0.9}[self.kind]
        return self.volume_ml * base

    def price(self):
        return 80 + len(self.ingredients) * 15


def task3():
    menu = [
        Coffee("американо", 250, False, 0),
        Coffee("латте", 350, True, 2),
        Tea("зелёный", 300, []),
        Tea("чёрный", 300, ["лимон", "мёд"]),
        Juice("апельсин", 300, True, 100),
        Juice("яблоко", 250, False, 50),
        Smoothie(["банан", "клубника", "йогурт"], 400, "фруктовый"),
        Smoothie(["шпинат", "огурец"], 350, "овощной"),
        Smoothie(["банан", "протеин", "молоко"], 400, "протеиновый"),
    ]
    for b in menu:
        print(b.line())
    low = min(menu, key=lambda b: b.calories())
    print("\nСамый низкокалорийный:", low.description(), f"({low.calories():.0f} ккал)")
    print("Самый дорогой:", max(menu, key=lambda b: b.price()).description())
    print(f"Стоимость всего меню: {sum(b.price() for b in menu):.1f} сом")


print("\n=== Задание 3 ===")
task3()


# Задание 4
class FileType(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def open_action(self):
        pass

    @abstractmethod
    def size_bytes(self):
        pass

    @abstractmethod
    def preview(self):
        pass

    def info(self):
        return f"{self.name:16s} | {self.size_bytes() / 1024:12.1f} КБ | {self.preview()}"


class TextFile(FileType):
    def __init__(self, name, lines, chars, encoding):
        super().__init__(name)
        self.lines = lines
        self.chars = chars
        self.encoding = encoding

    def open_action(self):
        return f"Открыт в текстовом редакторе: {self.name}"

    def size_bytes(self):
        return self.chars * (2 if self.encoding == "UTF-16" else 1)

    def preview(self):
        return f"текст, строк: {self.lines}, символов: {self.chars}, {self.encoding}"


class ImageFile(FileType):
    def __init__(self, name, width, height, fmt, depth_bits):
        super().__init__(name)
        self.width = width
        self.height = height
        self.fmt = fmt
        self.depth_bits = depth_bits

    def open_action(self):
        return f"Открыт в просмотрщике изображений: {self.name}"

    def size_bytes(self):
        raw = self.width * self.height * self.depth_bits / 8
        return int(raw * (0.1 if self.fmt == "JPEG" else 0.5 if self.fmt == "PNG" else 1))

    def preview(self):
        return f"изображение {self.width}x{self.height}, {self.fmt}, {self.depth_bits} бит"


class AudioFile(FileType):
    def __init__(self, name, duration_s, bitrate_kbps, channels):
        super().__init__(name)
        self.duration_s = duration_s
        self.bitrate_kbps = bitrate_kbps
        self.channels = channels

    def open_action(self):
        return f"Воспроизведение в аудиоплеере: {self.name}"

    def size_bytes(self):
        k = 2 if self.channels == "стерео" else 1
        return int(self.duration_s * self.bitrate_kbps * 1000 / 8 * (k / 2 if k == 1 else 1))

    def preview(self):
        return f"аудио {self.duration_s} с, {self.bitrate_kbps} кбит/с, {self.channels}"


class VideoFile(FileType):
    def __init__(self, name, duration_s, resolution, fps, codec):
        super().__init__(name)
        self.duration_s = duration_s
        self.resolution = resolution
        self.fps = fps
        self.codec = codec

    def open_action(self):
        return f"Воспроизведение в видеоплеере: {self.name}"

    def size_bytes(self):
        bitrate = {"480p": 1000, "720p": 2500, "1080p": 5000, "4K": 15000}[self.resolution]
        k = 0.6 if self.codec == "H.265" else 1.0
        return int(self.duration_s * bitrate * 1000 / 8 * k * self.fps / 30)

    def preview(self):
        return f"видео {self.duration_s} с, {self.resolution}, {self.fps} fps, {self.codec}"


def task4():
    files = [
        TextFile("readme.txt", 120, 5400, "UTF-8"),
        TextFile("notes.txt", 60, 2500, "UTF-16"),
        ImageFile("photo.jpg", 4000, 3000, "JPEG", 24),
        ImageFile("logo.png", 512, 512, "PNG", 32),
        AudioFile("song.mp3", 210, 320, "стерео"),
        AudioFile("voice.mp3", 90, 128, "моно"),
        VideoFile("clip.mp4", 120, "1080p", 30, "H.264"),
        VideoFile("film.mkv", 600, "4K", 60, "H.265"),
    ]
    for f in files:
        print(f.open_action())
    print()
    for f in files:
        print(f.info())
    total = sum(f.size_bytes() for f in files)
    print(f"\nОбщий размер: {total / 1024 / 1024:.2f} МБ")
    print("Самый большой:", max(files, key=lambda f: f.size_bytes()).name)


print("\n=== Задание 4 ===")
task4()


# Задание 5
class Insurance(ABC):
    def __init__(self, client):
        self.client = client

    @abstractmethod
    def monthly_premium(self):
        pass

    def annual_premium(self):
        return self.monthly_premium() * 12

    @abstractmethod
    def description(self):
        pass


class CarInsurance(Insurance):
    def __init__(self, client, car_price, experience, vehicle_type, accidents):
        super().__init__(client)
        self.car_price = car_price
        self.experience = experience
        self.vehicle_type = vehicle_type
        self.accidents = accidents

    def monthly_premium(self):
        rate = 0.004 + self.accidents * 0.001
        if self.experience < 3:
            rate += 0.002
        if self.vehicle_type == "грузовик":
            rate += 0.001
        return self.car_price * rate

    def description(self):
        return (f"Авто ({self.vehicle_type}) {self.car_price} сом, стаж {self.experience} л., "
                f"аварий: {self.accidents}")


class HealthInsurance(Insurance):
    def __init__(self, client, age, chronic, region, program):
        super().__init__(client)
        self.age = age
        self.chronic = chronic
        self.region = region
        self.program = program

    def monthly_premium(self):
        base = 1500 if self.program == "базовая" else 3000
        base += self.age * 15
        if self.chronic:
            base *= 1.5
        if self.region == "Бишкек":
            base *= 1.1
        return base

    def description(self):
        chronic = "есть хронические" if self.chronic else "нет хронических"
        return f"Здоровье ({self.program}), возраст {self.age}, {self.region}, {chronic}"


class TravelInsurance(Insurance):
    def __init__(self, client, days, country, trip_type, sport):
        super().__init__(client)
        self.days = days
        self.country = country
        self.trip_type = trip_type
        self.sport = sport

    def monthly_premium(self):
        per_day = 4.0 if self.trip_type == "турист" else 6.0
        if self.sport:
            per_day *= 1.8
        if self.country in ("США", "Канада"):
            per_day *= 2
        return per_day * self.days * 90 / 12 * 12 / 12

    def description(self):
        sport = "со спортом" if self.sport else "без спорта"
        return f"Путешествие ({self.trip_type}) {self.country}, {self.days} дн., {sport}"


class PropertyInsurance(Insurance):
    def __init__(self, client, kind, value, area, floor):
        super().__init__(client)
        self.kind = kind
        self.value = value
        self.area = area
        self.floor = floor

    def monthly_premium(self):
        rate = 0.002 if self.kind == "квартира" else 0.003
        if self.floor == 1:
            rate += 0.0005
        return self.value * rate + self.area * 5

    def description(self):
        return f"Имущество ({self.kind}) {self.value} сом, {self.area} кв.м, этаж {self.floor}"


def task5():
    portfolio = [
        CarInsurance("Айдар", 1200000, 8, "легковой", 0),
        CarInsurance("Бермет", 900000, 1, "легковой", 2),
        HealthInsurance("Эрлан", 35, False, "Бишкек", "расширенная"),
        HealthInsurance("Гуля", 58, True, "Ош", "базовая"),
        TravelInsurance("Нурбек", 14, "Турция", "турист", False),
        TravelInsurance("Алия", 7, "США", "бизнес", True),
        PropertyInsurance("Талант", "квартира", 4500000, 62, 1),
        PropertyInsurance("Самат", "дом", 8000000, 140, 2),
    ]
    for p in portfolio:
        print(f"{p.client:8s} | {p.description():66s} | "
              f"мес: {p.monthly_premium():9.2f} | год: {p.annual_premium():10.2f}")
    print(f"\nВсего за месяц: {sum(p.monthly_premium() for p in portfolio):.2f} сом")
    print(f"Всего за год: {sum(p.annual_premium() for p in portfolio):.2f} сом")
    by_type = {}
    for p in portfolio:
        by_type[p.__class__.__name__] = by_type.get(p.__class__.__name__, 0) + p.annual_premium()
    for k, v in by_type.items():
        print(f"  {k:18s} {v:12.2f}")


print("\n=== Задание 5 ===")
task5()


# Задание 6
class GameCharacter(ABC):
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp
        self.level = 1

    @abstractmethod
    def attack(self):
        pass

    @abstractmethod
    def defend(self, damage):
        pass

    @abstractmethod
    def level_up(self):
        pass

    def is_alive(self):
        return self.hp > 0

    def take_damage(self, damage):
        real = max(1, self.defend(damage))
        self.hp = max(0, self.hp - real)
        return real

    def __str__(self):
        return f"{self.__class__.__name__}({self.name}, HP={self.hp}, ур.{self.level})"


class Warrior(GameCharacter):
    def __init__(self, name, strength, armor, weapon, hp):
        super().__init__(name, hp)
        self.strength = strength
        self.armor = armor
        self.weapon = weapon

    def attack(self):
        return self.strength * 2 + (5 if self.weapon == "меч" else 3)

    def defend(self, damage):
        return damage - self.armor

    def level_up(self):
        self.level += 1
        self.strength += 3
        self.armor += 1
        self.hp += 20


class Mage(GameCharacter):
    def __init__(self, name, magic, mana, school, hp):
        super().__init__(name, hp)
        self.magic = magic
        self.mana = mana
        self.school = school

    def attack(self):
        if self.mana >= 10:
            self.mana -= 10
            return self.magic * 3
        return 4

    def defend(self, damage):
        return damage - 2

    def level_up(self):
        self.level += 1
        self.magic += 4
        self.mana += 15
        self.hp += 10


class Archer(GameCharacter):
    def __init__(self, name, accuracy, arrows, bow, hp):
        super().__init__(name, hp)
        self.accuracy = accuracy
        self.arrows = arrows
        self.bow = bow

    def attack(self):
        if self.arrows > 0:
            self.arrows -= 1
            return int(self.accuracy * 0.4) + (8 if self.bow == "арбалет" else 5)
        return 2

    def defend(self, damage):
        return damage - 3

    def level_up(self):
        self.level += 1
        self.accuracy += 3
        self.arrows += 10
        self.hp += 12


class Healer(GameCharacter):
    def __init__(self, name, healing, mana, protection, hp):
        super().__init__(name, hp)
        self.healing = healing
        self.mana = mana
        self.protection = protection

    def attack(self):
        if self.mana >= 5:
            self.mana -= 5
            self.hp += self.healing // 2
            return 6
        return 3

    def defend(self, damage):
        return damage - self.protection

    def level_up(self):
        self.level += 1
        self.healing += 3
        self.mana += 10
        self.protection += 1
        self.hp += 15


def task6():
    fighters = [
        Warrior("Конан", 12, 6, "меч", 150),
        Mage("Мерлин", 14, 100, "огонь", 90),
        Archer("Робин", 40, 20, "длинный", 100),
        Healer("Элиза", 10, 80, 4, 110),
    ]
    for f in fighters:
        print(f)
    print()
    rnd = 1
    while sum(f.is_alive() for f in fighters) > 1:
        print(f"--- Раунд {rnd} ---")
        alive = [f for f in fighters if f.is_alive()]
        for i, attacker in enumerate(alive):
            if not attacker.is_alive():
                continue
            targets = [f for f in alive if f.is_alive() and f is not attacker]
            if not targets:
                break
            nxt = alive[(i + 1) % len(alive)]
            if not nxt.is_alive() or nxt is attacker:
                nxt = targets[0]
            dmg = attacker.attack()
            real = nxt.take_damage(dmg)
            print(f"{attacker.name} атакует {nxt.name}: урон {real}, у цели HP={nxt.hp}")
            if not nxt.is_alive():
                print(f"{nxt.name} повержен")
        for f in fighters:
            if f.is_alive():
                f.level_up()
        rnd += 1
    winner = next(f for f in fighters if f.is_alive())
    print(f"\nПобедитель: {winner}")


print("\n=== Задание 6 ===")
task6()


# Задание 7
class EnergySource(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def generate(self, hours):
        pass

    @abstractmethod
    def efficiency(self):
        pass

    def annual_output(self):
        return self.generate(24 * 365)

    def info(self):
        return (f"{self.__class__.__name__:15s} | {self.name:14s} | КПД: {self.efficiency():5.1f}% | "
                f"за год: {self.annual_output() / 1000:12.1f} МВт·ч")


class SolarPanel(EnergySource):
    def __init__(self, name, area, eff, peak_kw, region):
        super().__init__(name)
        self.area = area
        self.eff = eff
        self.peak_kw = peak_kw
        self.region = region

    def efficiency(self):
        return self.eff

    def generate(self, hours):
        sun = {"экватор": 0.25, "средние широты": 0.17, "север": 0.10}[self.region]
        return self.peak_kw * hours * sun


class WindTurbine(EnergySource):
    def __init__(self, name, wind_speed, rotor_d, tower_h):
        super().__init__(name)
        self.wind_speed = wind_speed
        self.rotor_d = rotor_d
        self.tower_h = tower_h

    def efficiency(self):
        return 40.0

    def generate(self, hours):
        area = 3.14159 * (self.rotor_d / 2) ** 2
        power_w = 0.5 * 1.225 * area * self.wind_speed ** 3 * 0.4
        height_k = 1 + self.tower_h / 500
        return min(power_w / 1000 * height_k, 3000) * hours * 0.35


class HydroPower(EnergySource):
    def __init__(self, name, head_m, flow, eff):
        super().__init__(name)
        self.head_m = head_m
        self.flow = flow
        self.eff = eff

    def efficiency(self):
        return self.eff

    def generate(self, hours):
        power_kw = 9.81 * self.head_m * self.flow * self.eff / 100
        return power_kw * hours


class NuclearReactor(EnergySource):
    def __init__(self, name, power_mw, eff, load_factor):
        super().__init__(name)
        self.power_mw = power_mw
        self.eff = eff
        self.load_factor = load_factor

    def efficiency(self):
        return self.eff

    def generate(self, hours):
        return self.power_mw * 1000 * hours * self.load_factor


def task7():
    sources = [
        SolarPanel("Солнечная-1", 20000, 20, 4000, "экватор"),
        SolarPanel("Солнечная-2", 20000, 18, 3600, "север"),
        WindTurbine("Ветряк-1", 9, 100, 120),
        WindTurbine("Ветряк-2", 12, 120, 140),
        HydroPower("ГЭС Токтогул", 140, 300, 90),
        NuclearReactor("АЭС-1", 1000, 33, 0.9),
    ]
    for s in sources:
        print(s.info())
    print()
    print("Выработка за 10 часов (кВт·ч):")
    for s in sources:
        print(f"  {s.name:14s} {s.generate(10):12.1f}")
    print("\nЛидер года:", max(sources, key=lambda s: s.annual_output()).name)
    print("Сортировка по годовой выработке:")
    for s in sorted(sources, key=lambda s: s.annual_output(), reverse=True):
        print(f"  {s.name:14s} {s.annual_output() / 1000:12.1f} МВт·ч")


print("\n=== Задание 7 ===")
task7()


# Задание 8
class Trip(ABC):
    @abstractmethod
    def cost(self):
        pass

    @abstractmethod
    def duration_hours(self):
        pass

    @abstractmethod
    def co2_emission(self):
        pass

    def info(self):
        return (f"{self.title():24s} | {self.cost():9.1f} сом | "
                f"{self.duration_hours():6.2f} ч | CO2: {self.co2_emission():7.2f} кг")

    def title(self):
        return self.__class__.__name__


class TaxiTrip(Trip):
    def __init__(self, km, price_per_km, level, rush_hour):
        self.km = km
        self.price_per_km = price_per_km
        self.level = level
        self.rush_hour = rush_hour

    def cost(self):
        k = {"эконом": 1.0, "комфорт": 1.3, "бизнес": 1.8}[self.level]
        return self.km * self.price_per_km * k * (1.5 if self.rush_hour else 1.0)

    def duration_hours(self):
        return self.km / (30 if self.rush_hour else 60)

    def co2_emission(self):
        return self.km * 0.17


class BusTrip(Trip):
    def __init__(self, route, ticket, transfers, km):
        self.route = route
        self.ticket = ticket
        self.transfers = transfers
        self.km = km

    def cost(self):
        return self.ticket * (self.transfers + 1)

    def duration_hours(self):
        return self.km / 45 + self.transfers * 0.4

    def co2_emission(self):
        return self.km * 0.03

    def title(self):
        return f"BusTrip {self.route}"


class AirTrip(Trip):
    def __init__(self, distance, travel_class, extra_baggage_kg):
        self.distance = distance
        self.travel_class = travel_class
        self.extra_baggage_kg = extra_baggage_kg

    def cost(self):
        k = {"эконом": 1.0, "бизнес": 2.5, "первый": 4.0}[self.travel_class]
        return self.distance * 6 * k + self.extra_baggage_kg * 150

    def duration_hours(self):
        return self.distance / 800 + 3

    def co2_emission(self):
        return self.distance * 0.25


class TrainTrip(Trip):
    def __init__(self, distance, carriage, speed):
        self.distance = distance
        self.carriage = carriage
        self.speed = speed

    def cost(self):
        k = {"плацкарт": 1.0, "купе": 1.6, "СВ": 2.5}[self.carriage]
        return self.distance * 1.8 * k

    def duration_hours(self):
        return self.distance / self.speed

    def co2_emission(self):
        return self.distance * 0.04


def task8():
    trips = [
        TaxiTrip(650, 25, "комфорт", False),
        BusTrip("Бишкек-Ош", 1500, 0, 650),
        BusTrip("Бишкек-Ош (пересадка)", 1100, 1, 700),
        AirTrip(650, "эконом", 0),
        AirTrip(650, "бизнес", 10),
        TrainTrip(650, "купе", 60),
        TrainTrip(650, "плацкарт", 50),
    ]
    for t in trips:
        print(t.info())
    print()
    print("Самый дешёвый:", min(trips, key=lambda t: t.cost()).title())
    print("Самый быстрый:", min(trips, key=lambda t: t.duration_hours()).title())
    print("Самый экологичный:", min(trips, key=lambda t: t.co2_emission()).title())

    def norm(values):
        lo, hi = min(values), max(values)
        return [(v - lo) / (hi - lo) if hi != lo else 0 for v in values]

    c = norm([t.cost() for t in trips])
    d = norm([t.duration_hours() for t in trips])
    e = norm([t.co2_emission() for t in trips])
    scores = [0.4 * c[i] + 0.4 * d[i] + 0.2 * e[i] for i in range(len(trips))]
    best = trips[scores.index(min(scores))]
    print("Оптимальный маршрут:", best.title())
    print(best.info())


print("\n=== Задание 8 ===")
task8()