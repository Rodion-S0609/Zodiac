from datetime import date

class ZodiacModel:

    zodiac = [
        ("capricorn", (1, 20)),
        ("aquarius", (2, 19)),
        ("pisces", (3, 21)),
        ("aries", (4, 20)),
        ("taurus", (5, 21)),
        ("gemini", (6, 22)),
        ("cancer", (7, 23)),
        ("leo", (8, 23)),
        ("virgo", (9, 24)),
        ("libra", (10, 24)),
        ("scorpio", (11, 23)),
        ("sagittarius", (12, 22)),
        ("capricorn", (12, 32))
    ]

    def validate_date(self, d, m, y):
        date(y, m, d)

    def get_sign(self, d, m):
        for sign, (mm, dd) in self.zodiac:
            if (m, d) < (mm, dd):
                return sign
        return "capricorn"
