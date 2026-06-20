#===================================================
# MODELS.PY --> Define las tablas de la base de datos
# Cada clase representa una tabla, y cada atributo
# (Column) representa una columna de esa tabla
#===================================================

from sqlalchemy import Column, Integer, String, Float
from database import Base

#------------------------------------------------------
# TABLA DE PRODUCTOS 
#------------------------------------------------------

class Producto(Base):
    __tablename__ = "productos"
    
    id = Column(Integer, primary_key=True, index=True)  #Clave principal se autogenera 
    nombre = Column(String)
    precio = Column(Float)
    stock = Column(Integer)
    
#------------------------------------------------------
# TABLA CLIENTES 
#------------------------------------------------------

class Cliente(Base):
    __tablename__ = "clientes"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String)
    email = Column(String)
    
#------------------------------------------------------
# TABLA VENTAS 
# Relaciona un cliente con un producto a través de
# sus respectivos ids
#------------------------------------------------------
class Venta(Base):
    __tablename__ = "ventas"
    
    id = Column(Integer, primary_key= True, index= True)
    Cliente_id = Column(Integer)    #ID del cliente que hizo la compra
    Producto_id = Column(Integer)   #ID del producto comprado 
    cantidad = Column(Integer)      #cantidad comprada 
    
    