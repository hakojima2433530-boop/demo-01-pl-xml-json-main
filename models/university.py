import py_serializable

@py_serializable.serializable_class
class University:
  def __init__(self, *, Name: str, location: str, ranking: str, total_students: str, tuition_fee: str) -> None:
    self._Name = Name
    self._location = location
    self._ranking = ranking
    self._total_students = total_students
    self._tuition_fee = tuition_fee

  @property
  def Name(self) -> str:
    return self._Name
  
  @property
  def location(self) -> str:
    return self._location
  
  @property
  def ranking(self) -> str:
    return self._ranking
  
  @property
  def total_students(self) -> str:
    return self._total_students
  
  @property
  def tuition_fee(self) -> str:
    return self._tuition_fee