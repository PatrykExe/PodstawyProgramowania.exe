class EnergiaObiektu:
  def __init__(self, m, v, Ep0, d_h):
    self.m = m
    self.__v = v
    self._Ep0 = Ep0
    self.d_h = d_h
  def Ep(self):
    return self._Ep0 + self.m * 9.81 * self.d_h
  def Ek(self):
    return self.m * self.__v ** 2 / 2
  @property
  def v(self):
    return f'v = {self.__v} m/s'
  @v.setter
  def v(self, value):
    self.__v = value

obiekt = EnergiaObiektu(2, 4, 50, 10)
print(obiekt.Ep())
print(obiekt.Ek())
print(obiekt._Ep0) #Dostęp bespośredni to pola chronionego
print(obiekt._EnergiaObiektu__v) #Dostęp bezpośredni do pola prywatnego
#print(obiekt.Ep0) Co to to nie
#print(obiekt.v)   Co to to nie
