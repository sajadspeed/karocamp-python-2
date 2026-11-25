from banks import BlueBank, MeliBank
from reporters import EmailReporter, WhatsAppReporter

illia_account = BlueBank(
    name="Illia", mojoodi=1.2, blocked=True, reporter=WhatsAppReporter()
)
kroush_account = MeliBank(name="KRSH", mojoodi=15, reporter=WhatsAppReporter())
arash_account = BlueBank(name="Arash Joon", mojoodi=1.3)
ali_account = MeliBank(name="Ali Joon", mojoodi=5)
sajad_account = MeliBank(name="Sajad Speed", mojoodi=5000000000)

# kroush_account.transfer(illia_account, 5)
# ali_account.transfer(sajad_account, 4)

result = illia_account + kroush_account
print(result)
