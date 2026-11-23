class Reporter:
    def send(self, message: str):
        pass


class SMSReporter(Reporter):
    def send(self, message: str):
        print(f"SMS: [{message}]")


class EmailReporter(Reporter):
    def send(self, message: str):
        print(f"EMAIL: [{message}]")


class TelgramReporter(Reporter):
    def send(self, message: str):
        print(f"TELEGRAM: [{message}]")


class FileReporter(Reporter):
    def send(self, message: str):
        pass
