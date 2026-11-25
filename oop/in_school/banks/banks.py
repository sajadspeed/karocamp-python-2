from __future__ import annotations
from reporters import Reporter, SMSReporter


class BankAccount:
    def __init__(
        self,
        name,
        mojoodi: float = 0,
        blocked=False,
        reporter: Reporter = SMSReporter(),
    ):
        self.name = name
        self._mojoodi = mojoodi
        self.blocked = blocked
        self.reporter = reporter

    def transfer(self, maghsad: BankAccount, mablagh):
        if self._bardasht(mablagh):
            if maghsad._variz(mablagh) == False:
                self._variz(mablagh)

        return True

    def _bardasht(self, mablagh):
        if self._valid_bardasht(mablagh):
            self._mojoodi -= mablagh
            self.reporter.send(f"BARDASHT | {self.name} | {mablagh} | {self._mojoodi}")
            return True
        return False

    def _variz(self, mablagh):
        if self._valid_variz():
            self._mojoodi += mablagh
            self.reporter.send(f"VARIZ | {self.name} | {mablagh} | {self._mojoodi}")
            return True
        return False

    def _valid_variz(self):
        return self.blocked == False

    def _valid_bardasht(self, mablagh):
        return self._mojoodi >= mablagh and self.blocked == False

    def __str__(self):
        return self.name

    def __add__(self, other):
        return self._mojoodi + other._mojoodi


class BlueBank(BankAccount):
    def __init__(
        self,
        name,
        mojoodi: float = 0,
        blocked=False,
        reporter: Reporter = SMSReporter(),
    ):
        super().__init__(name, mojoodi, blocked, reporter)
        self.bank_name = "Blue"


class MeliBank(BankAccount):
    def __init__(
        self,
        name,
        mojoodi: float = 0,
        blocked=False,
        reporter: Reporter = SMSReporter(),
    ):
        super().__init__(name, mojoodi, blocked, reporter)
        self.bank_name = "Meli"
