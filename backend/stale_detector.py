import re
from datetime import datetime


class StaleDetector:

    def __init__(self):

        self.current_year = datetime.now().year

        # Technologies considered outdated
        self.deprecated_keywords = [

            "tls 1.0",
            "tls 1.1",
            "sslv2",
            "sslv3",
            "sha1",
            "md5",
            "des",
            "3des",
            "rc4",
            "windows server 2008",
            "windows server 2012",
            "ftp",
            "telnet"

        ]

    # ----------------------------------------
    # Detect outdated technologies
    # ----------------------------------------

    def check_keywords(self, sentence):

        sentence = sentence.lower()

        for keyword in self.deprecated_keywords:

            if keyword in sentence:

                return keyword

        return None

    # ----------------------------------------
    # Detect old review year
    # ----------------------------------------

    def check_year(self, sentence):

        years = re.findall(r"\b(19\d{2}|20\d{2})\b", sentence)

        for year in years:

            year = int(year)

            if self.current_year - year >= 3:

                return year

        return None

    # ----------------------------------------
    # Detect stale policies
    # ----------------------------------------

    def detect(self, parsed_policies):

        stale = []

        for item in parsed_policies:

            keyword = self.check_keywords(item["sentence"])

            if keyword:

                stale.append({

                    "policy": item["policy"],

                    "reason": f"Uses deprecated technology ({keyword})",

                    "sentence": item["sentence"]

                })

                continue

            year = self.check_year(item["sentence"])

            if year:

                stale.append({

                    "policy": item["policy"],

                    "reason": f"References old year ({year})",

                    "sentence": item["sentence"]

                })

        return stale


# ==========================================
# Public Function
# ==========================================

def detect_stale(parsed_policies):

    detector = StaleDetector()

    return detector.detect(parsed_policies)