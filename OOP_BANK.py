
import time 
r = "\033[91m"
g = "\033[92m"
y = "\033[93m"
b = "\033[94m"
re = "\033[0m"
print(f"{g}                ========================")
print("	           WELCOME TO OUR ATM")
print(f"                ========================")
class Bank:
	def __init__(self,name,number,balance):
		self.name = name
		self.number = number
		self.balance = balance
	def show(self):
			try:
				print(f"{g}Processing...{re}")
				time.sleep(1.5)
				pin = int(input(f"{y}Enter Your Pin{re}\n"))
				print(f"{g}Processing...{re}")
				time.sleep(1.5)
				if pin == 2530:
					
					print(f"Name: {y}{self.name}{re}")
					print(f"Account Number: {y}{self.number}{re}")
					print(f"Account Balance:{y} {self.balance}{re}\n")
				elif pin != 2530:
					print(f"{r}Wrong Password!{re}\n")
			except ValueError:
				print(f"{r}Enter numbers only!{re}")
	def withdraw(self):
			try:
				print(f"{g}Processing...{re}")
				time.sleep(1.5)
				amount = int(input(f"{y}Enter Withdraw Amount{re}\n"))
				pin = int(input(f"{y}Enter Pin To Withdraw{re}\n"))
				print(f"{g}Processing...{re}")
				time.sleep(2)
				if pin == 2530 and amount%100 == 0 and amount <=10000 and amount <= self.balance:
					print(f"{g}Withdraw of {amount} Succesful!\n")
					self.balance= self.balance-amount
					print(f"Avl Bal: {self.balance}{re}")
				elif pin != 2530:
					print(f"{r}Wrong Pin!{re}\n")
				elif amount > self.balance:
					print(f"{r}Low Balance{re}!")
				elif amount <1 or amount > 10000:
					print(f"{r}Enter Amount 100 To 10000{re}\n")
				elif amount%100 != 0:
					print(f"{r}Enter Amount In Multiple Of 100{re}\n")
				
				
			except ValueError:
				print(f"{r}Enter Pin Or Amount In Numbers Only!{re}")
	def deposit(self):
		try:
			print(f"{g}Processing...{re}")
			time.sleep(1)
			amount = int(input(f"{y}Enter Amount To Deposit{re}\n"))
			pin = int(input(f"{y}Enter Pin To Deposit{re}\n"))
			print(f"{g}Processing...{re}")
			time.sleep(1.5)
			if amount <= 10000 and pin == 2530:
				print(f"{g}{amount} Deposit Succesfuly!")
				self.balance = self.balance+amount
				print(f"Avl Bal: {self.balance}{re}\n")
			elif pin != 2530:
				print(f"{r}Wrong Pin!{re}")
		except ValueError:
			print(f"{r}Enter Pin Or Amount In Numbers Only!{re}\n")
	def check_balance(self):
		try:
			print(f"{g}Processing...{re}")
			time.sleep(1.5)
			pin = int(input(f"{y}Enter Pin To Check Balance{re}\n"))
			print(f"{g}Processing...{re}")
			time.sleep(1.5)
			if pin == 2530:
				print(f"{g}Avl Bal: {self.balance}{re}")
				print("")
			elif pin != 2530:
				print(f"{r}Wrong Pin!{re}\n")
		except ValueError:
			print(f"{r}Enter Pin In Numbers Only!{re}\n")	

c1 =Bank("Ishraj Kumar", 7164000,5000)
g = "\033[92m"

while True:
	op = input(f"{y}Please Select:{re}\n{b}1.Show Details\n2.Withdraw Cash\n3.Deposit Cash\n4.Check Balance\n5.Exit{re}\n")
	if op == "1":
		c1.show()
	elif op == "2":
		c1.withdraw()
	elif op == "3":
		c1.deposit()
	elif op == "4":
		c1.check_balance()
	elif op == "5":
		print(f"{g}THANK YOU FOR USING OUR ATM")
		time.sleep(1.5)
		break
	else:
		print(f"{r}Select A Valid Options{re}\n")
	