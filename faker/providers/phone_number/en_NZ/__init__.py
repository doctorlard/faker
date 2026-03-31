from .. import Provider as PhoneNumberProvider


# ITU Dialing Plan: https://www.itu.int/oth/T0202000099/en
class Provider(PhoneNumberProvider):

    # Repeated approximately by popularity
    cellphone_provider_codes = [
        "20",     # Voyager / Vocus / Skinny / old Vital (Teamtalk) numbers
        "21",     # One NZ (formerly Vodafone)
        "21",
        "21",
        "22",     # 2°
        "22",
        # "240",  # Scott Base (Antarctica)
        # "25"    # Formerly Telecom, not used
        # "26",   # Paging services, radios
        "27",     # Spark (formerly Telecom)
        "27",
        "27",
        "27",
        "28",     # 2Talk, Vocus
        "29",     # One NZ (old TelstraClear numbers)
    ]

    # Repeated approximately by population density
    area_codes = [
        # "1",    # Direct switch services
        "3",      # South Island
        "3",
        "4",      # Wellington
        "4",
        # "508",  # Alternative tollfree
        "6",      # Lower North Island
        "7",      # Central North Island
        # "8",    # Various services, incl. 800 tollfree
        # "900",  # Premium rate services
        "9",      # Auckland and Northland
        "9",
        "9",
        "9",
        "9",
    ]

    telephone_formats = (
        # Local calls
        "%## ####",
        "%##-####",
        "%######",
        # National dialing
        "0{{area_code}} %## ####",
        "0{{area_code}} %##-####",
        "0{{area_code}}-%##-####",
        "0{{area_code}} %######",
        # Optional parenthesis
        "(0{{area_code}}) %## ####",
        "(0{{area_code}}) %##-####",
        "(0{{area_code}}) %######",
        # International drops the 0
        "+64 {{area_code}} %## ####",
        "+64 {{area_code}} %##-####",
        "+64 {{area_code}} %######",
        "+64-{{area_code}}-%##-####",
        "+64{{area_code}}%######",
        # Incorrect, (0) should be omitted, but Bruce Businessguy often writes it this way
        "+64 (0) {{area_code}} %## ####",
        "+64 (0){{area_code}} %## ####",
        "+64-0-{{area_code}}-%##-####",
    )

    cellphone_formats = (
        "0{{cellphone_provider_code}} %## ####",
        "0{{cellphone_provider_code} %##-####",
        "0{{cellphone_provider_code}}-%##-####",
        "0{{cellphone_provider_code}} %######",
    )

    msisdn_formats = (
        "64{{cellphone_provider_code}}%######",
    )

    formats = telephone_formats + cellphone_formats


    def area_code(self) -> str:
        return self.random_element(self.area_codes)


    def cellphone_provider_code(self) -> str:
        return self.random_element(self.cellphone_provider_codes)


    def telephone_number(self) -> str:
        pattern: str = self.random_element(self.telephone_formats)
        return self.numerify(self.generator.parse(pattern))


    def cellphone_number(self) -> str:
        pattern: str = self.random_element(self.cellphone_formats)
        return self.numerify(self.generator.parse(pattern))


    def phone_number(self) -> str:
        pattern: str = self.random_element(self.formats)
        return self.numerify(self.generator.parse(pattern))


    def msisdn(self) -> str:
        return self.numerify(self.generator.parse(self.random_element(self.msisdn_formats)))
