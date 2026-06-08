def func(*args):
    sum=0
    for i in args:
        sum +=i
    print(sum)
func(3,4,4,4,3,3)

def describe_person(**kwargs):
	for key,value in kwargs.items():
		print(f"{key}:{value}")
describe_person(name="kophyo",age=21)

def func(restaurant, **kwargs):
		  print(f"Ordering from {restaurant}")
		  for item,quantity in kwargs.items():
				  print(f"{item} : {quantity}")

func("ရွှေကံ့ကော်", လက်ဖက်ထမင်း = "၄ပွဲ", မုန်ဟင်းခါး = "၅ပွဲ",မုန်ဟင်းခါးသုပ် = "၆ပွဲ")


class လူ:
    def __init__(self,**kwargs):
        self.နာမည် = kwargs.get("နာမည်")
        self.အသက် = kwargs.get("အသက်")
        self.ခံစားချက် = kwargs.get("ခံစားချက်")

    def introduce(self):
        print(f"ကျတော့်နာမည် {self.နာမည်} ဖြစ်ပါတယ်။ အသက်{self.အသက်} ရှိပါပြီ။ ဒီကဘာကြီးမာ နေရတာ {self.ခံစားချက်}။")

ကိုဖြိုး = လူ(နာမည်="ကိုဖြိုး",အသက်="၂၁",ခံစားချက်="ပျော်ပါတယ်")
ကိုဖြိုး.introduce()