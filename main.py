#========================================================
# MAIN.PY --> Archivo principal de la API
# Conecta FastAPI con la base de datos y define
# todos los endpoints (rutas) de la aplicación 
#========================================================

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import Sessionlocal, engine
from pydantic import BaseModel
import models

#crea las tablas en la base de datos automaticamente 
# (si ya existe no hace nada)
models.Base.metadata.create_all(bind=engine)

# Instancia principal de la aplicación FastAPI
app = FastAPI()

#--------------------------------------------------------
# DEPENDENCIA: sessión de basae de datos
#--------------------------------------------------------
# Esta función abre una conexión a la base de datos,
# la trae al endpoint que la necesite y la cierra 
# automaticamente  

def get_db():
    db = Sessionlocal()
    try:
        yield db 
    finally:
        db.close()
        
#--------------------
# ENDPOINT RAIZ      
#-------------------  
@app.get("/")
def inicio():
    return {"mensaje": "bienvenido a la Api de la tienda"}
 
 

#---------------------------------------------------------
# ESQUEMA PYDANTIC
#---------------------------------------------------------
# Clases que define que espera recibir la API en los endpoint, 
# los valida automáticamente

class ProductoSchema(BaseModel):
    nombre: str 
    precio: float 
    stock: int 
    
#clase de clientes 
class ClienteSchema(BaseModel):
    nombre: str
    email: str
    
#clase de ventas 
class VentaSchema(BaseModel):
    Cliente_id: int
    Producto_id: int
    cantidad: int 
    
#-----------------------------
# API DE PRODUCTOS 
#-----------------------------
    
#get/productos --> muestra todos los productos 
@app.get("/productos")
def get_productos(db: Session = Depends(get_db)):
    return db.query(models.Producto).all()

#get/productos/{id} --> buscar producto por id 
@app.get("/productos/{id}")
def get_producto(id:int, db: Session = Depends(get_db)):
    producto = db.query(models.Producto).filter(models.Producto.id == id).first()
    if producto: 
        return producto
    return {"error": "producto no encontrado"}

#post/productos --> agrega producto a la base de datos 
@app.post("/productos")
def agregar_producto(producto: ProductoSchema, db: Session = Depends(get_db)):
    nuevo = models.Producto(**producto.dict())  #convierte el esquema a un objeto del modelo 
    db.add(nuevo)         #prepara el objeto para guardarlo
    db.commit()           #guarda los cambios en la base de datos 
    db.refresh(nuevo)     #actualiza con id automaticamente
    return {"mensaje": "producto agregado correctamente", "producto": nuevo}
   
#put/productos --> actualizar producto existente 
@app.put("/productos/{id}")
def actualizar_producto(id: int, producto: ProductoSchema, db: Session = Depends(get_db)):
    producto_db = db.query(models.Producto).filter(models.Producto.id == id).first()
    if producto_db:
        #modifica los campos del objeto encontrado
        producto_db.nombre = producto.nombre
        producto_db.precio = producto.precio
        producto_db.stock = producto.stock 
        db.commit()  #guarda los cambios 
        return {"mensaje": "producto actualizado correctamente", "producto": producto_db}
    return {"error": "producto no encontrado"}

#delete/productos --> borrar  producto existente 
@app.delete("/productos/{id}")
def eliminar_producto(id: int, db: Session = Depends(get_db)):
    producto_db = db.query(models.Producto).filter(models.Producto.id == id).first()
    if producto_db:
        db.delete(producto_db)  #marca el objeto para eliminarlo
        db.commit()             #confirma la eliminación 
        return {"mensaje": "producto eliminado correctamente"}
    return { "error": "producto no encontrado"}


#---------------------------------------------------
# API DE CLIENTES 
#--------------------------------------------------- 

#get/clientes --> muestra todos los clientes 
@app.get("/clientes")
def get_clientes(db: Session = Depends(get_db)):
    return db.query(models.Cliente).all()

#get/clientes/{id} --> busca clientes por id 
@app.get("/clientes/{id}")
def get_cliente(id: int, db: Session = Depends(get_db)):
    cliente = db.query(models.Cliente).filter(models.Cliente.id == id).first()
    if cliente:
        return cliente 
    return {"error": "cliente no encontrado"}

#post/clientes --> agregar nuevo cliente
@app.post("/clientes")
def agregar_cliente(cliente: ClienteSchema, db: Session = Depends(get_db)):
    nuevo = models.Cliente(**cliente.dict())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return {"mensaje": "Cliente agragado correctamente", "cliente": nuevo}

#put/clientes --> actualizar un cliente existente
@app.put("/clientes/{id}")
def actualizar_cliente(id: int, cliente: ClienteSchema, db: Session = Depends(get_db)):
    cliente_db = db.query(models.Cliente).filter(models.Cliente.id == id).first()
    if cliente_db:
        cliente_db.nombre = cliente.nombre
        cliente_db.email = cliente.email
        db.commit()
        return {"mensaje": "cliente actualizado correctamente"}
    return {"error": "cliente no encontrado"}

#delete/clientes --> borrar cliente existente 
@app.delete("/clientes/{id}")
def borrar_cliente(id: int, db: Session = Depends(get_db)):
    cliente_db = db.query(models.Cliente).filter(models.Cliente.id == id).first()
    if cliente_db:
        db.delete(cliente_db)
        db.commit()
        return {"mensaje": "cliente borrado correctamente"}
    return {"error":  "cliente no encontrado"}

#-------------------------------------------------
# API DE VENTAS 
#-------------------------------------------------

#get/ventas --> muestra todas las ventas 
@app.get("/ventas")
def get_ventas(db: Session = Depends(get_db)):
    return db.query(models.Venta).all()

#post/ventas --> agrega una venta 
#Antes de guardarla verifica que el cliente y el producto existan 
@app.post("/ventas")
def agregar_venta(venta: VentaSchema, db: Session = Depends(get_db)): 

#manejo de errores --> si el cliente, o el producto no existe 
    
    #validar que el cliente exista
    cliente = db.query(models.Cliente).filter(models.Cliente.id == venta.Cliente_id).first()
    if not cliente:
        raise HTTPException(status_code=404, detail="cliente no encontrado")
    
    #validar que el producto exista 
    producto = db.query(models.Producto).filter(models.Producto.id == venta.Producto_id).first()
    if not producto:
        raise HTTPException(status_code=404, detail="producto no encontrado")
    
    nueva = models.Venta(**venta.dict())
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    return {"mensaje": "venta agregada correctamente", "venta": nueva}

    
    