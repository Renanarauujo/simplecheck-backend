from datetime import datetime

class TimeUtils:
    @staticmethod
    def to_str(date: datetime) -> str:
        """
        Converte datetime → string no formato usado pelo banco.
        """
        return date.strftime("%Y-%m-%d")

    @staticmethod
    def to_date(date_str: str) -> datetime:
        """
        Converte string → datetime no formato usado pelo banco.
        """
        return datetime.strptime(date_str, "%Y-%m-%d")
