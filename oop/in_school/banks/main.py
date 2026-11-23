from banks import BlueBank, MeliBank
from reporters import EmailReporter

illia_account = BlueBank(
    name="Illia", mojoodi=1.2, blocked=True, reporter=EmailReporter()
)
kroush_account = MeliBank(name="KRSH", mojoodi=15, reporter=EmailReporter())
arash_account = BlueBank(name="Arash Joon", mojoodi=1.3)
ali_account = MeliBank(name="Ali Joon", mojoodi=5)
sajad_account = MeliBank(name="Sajad Speed", mojoodi=5000000000)

kroush_account.transfer(illia_account, 5)
ali_account.transfer(sajad_account, 4)
