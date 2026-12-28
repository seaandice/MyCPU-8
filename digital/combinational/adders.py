#导入bit类和logicgate类
import sys
from pathlib import Path

if __name__=="__main__"and not __package__:
   project_root =Path(__file__).resolve().parents[2]
   sys.path.insert(0,str(project_root))


from core.bit import Bit
from digital.gates import LogicGate
class HalfAdder:

   @staticmethod
   def add(a:Bit,b:Bit)->tuple[Bit,Bit]:
      sum_bit=LogicGate.xor_gate(a,b)
      carry_bit=LogicGate.and_gate(a,b)
      return sum_bit,carry_bit

if __name__=="__main__":
   a=Bit(True)
   b=Bit(False)
   sum_bit,carry_bit=HalfAdder.add(a,b)
   print(f"a={a},b={b},sum={sum_bit},carry={carry_bit}")

