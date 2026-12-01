from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey, Text
from database import Base

class Usuario(Base):
    __tablename__ = "usuarios"

    id_usuario = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    password = Column(String(100), nullable=False)
    rol = Column(String(50), nullable=False)


class Vehiculo(Base):
    __tablename__ = "vehiculos"

    id_vehiculo = Column(Integer, primary_key=True, index=True)
    placa = Column(String(20), unique=True, nullable=False)
    sede_asignada = Column(String(100), default="Por Asignar")
    marca = Column(String(100), default="Por Especificar")
    modelo = Column(String(100), default="Por Especificar")
    anio = Column(Integer, default=2024)
    numero_vin = Column(String(100), default="S/N")
    descripcion = Column(String(255), default="")
    kilometraje_actual = Column(Float, default=0.0)
    tiene_gps = Column(Boolean, default=False)
    empresa_gps = Column(String(100), default="")
    vencimiento_gps = Column(String(10), default="")
    url_tive = Column(String(255), default="")
    url_registrada = Column(String(255), default="")


class Seguro(Base):
    __tablename__ = "seguros"

    id_seguro = Column(Integer, primary_key=True, index=True)
    id_vehiculo = Column(Integer, ForeignKey("vehiculos.id_vehiculo"), nullable=False)
    tipo_seguro = Column(String(100), nullable=False)
    compania_seguros = Column(String(100), nullable=False)
    broker = Column(String(100), default="N/A")
    costo_prima = Column(Float, default=0.0)
    numero_poliza = Column(String(100), nullable=False)
    fecha_inicio = Column(String(10), nullable=False)
    fecha_vencimiento = Column(String(10), nullable=False)
    url_adjunto = Column(String(255), default="")


class Documento(Base):
    __tablename__ = "documentos"

    id_documento = Column(Integer, primary_key=True, index=True)
    id_vehiculo = Column(Integer, ForeignKey("vehiculos.id_vehiculo"), nullable=False)
    tipo_documento = Column(String(100), nullable=False)
    entidad_emisora = Column(String(100), nullable=False)
    numero_documento = Column(String(100), nullable=False)
    fecha_emision = Column(String(10), nullable=False)
    fecha_vencimiento = Column(String(10), nullable=False)
    url_adjunto = Column(String(255), default="")


class ServicioGPS(Base):
    __tablename__ = "servicios_gps"

    id_gps = Column(Integer, primary_key=True, index=True)
    id_vehiculo = Column(Integer, ForeignKey("vehiculos.id_vehiculo"), nullable=False)
    empresa_gps = Column(String(100), nullable=False)
    fecha_inicio = Column(String(10), nullable=False)
    fecha_vencimiento = Column(String(10), nullable=False)


class Llanta(Base):
    __tablename__ = "llantas"

    id_llanta = Column(Integer, primary_key=True, index=True)
    id_vehiculo = Column(Integer, ForeignKey("vehiculos.id_vehiculo"), nullable=False)
    codigo = Column(String(100), default="S/C")
    marca = Column(String(100), nullable=False)
    modelo = Column(String(100), nullable=False)
    posicion = Column(String(100), nullable=False)
    
    # --- CAMBIO FASE 1.1: CAMPO AGREGADO PARA CONTROL DE REENCAUCHE ---
    tipo_banda = Column(String(50), default="Original")
    
    fecha_instalacion = Column(String(10), nullable=False)
    km_instalacion = Column(Float, default=0.0)
    horometro_instalacion = Column(Float, default=0.0)
    estado_llanta = Column(String(50), default="INSTALADA")


class Reparacion(Base):
    __tablename__ = "reparaciones"

    id_reparacion = Column(Integer, primary_key=True, index=True)
    id_vehiculo = Column(Integer, ForeignKey("vehiculos.id_vehiculo"), nullable=False)
    tipo_mantenimiento = Column(String(100), nullable=False)
    taller_servicio = Column(String(100), nullable=False)
    responsable_reparacion = Column(String(100), nullable=False)
    fecha_ingreso = Column(String(10), nullable=False)
    descripcion_falla = Column(String(255), default="")


class OperacionDiaria(Base):
    __tablename__ = "operaciones_diarias"

    id_operacion = Column(Integer, primary_key=True, index=True)
    id_vehiculo = Column(Integer, ForeignKey("vehiculos.id_vehiculo"), nullable=False)
    chofer = Column(String(150), nullable=False)
    fecha_operacion = Column(String(10), nullable=False)
    tipo_trabajo = Column(String(150), nullable=False)
    ruta_origen_destino = Column(String(200), default="")
    carga_toneladas = Column(Float, default=0.0)
    numero_viajes = Column(Integer, default=0)
    km_horometro_inicial = Column(Float, default=0.0)
    km_horometro_final = Column(Float, default=0.0)
    
    # --- CAMBIO FASE 1.1: CAMPO AGREGADO PARA KILOMETRAJE SEPARADO DEL HORÓMETRO ---
    kilometraje_manual = Column(Float, nullable=True, default=0.0)
    
    galones_combustible = Column(Float, default=0.0)
    costo_combustible = Column(Float, default=0.0)
    grifo_surtidor = Column(String(100), default="")
    observaciones = Column(String(255), default="")
    galones_urea = Column(Float, default=0.0)
    costo_urea = Column(Float, default=0.0)


class MovimientoLlanta(Base):
    __tablename__ = "movimientos_llantas"

    id_movimiento = Column(Integer, primary_key=True, index=True)
    id_llanta = Column(Integer, ForeignKey("llantas.id_llanta"), nullable=False)
    id_vehiculo_origen = Column(Integer, nullable=True)
    posicion_origen = Column(String(100), nullable=True)
    id_vehiculo_destino = Column(Integer, ForeignKey("vehiculos.id_vehiculo"), nullable=False)
    posicion_destino = Column(String(100), nullable=False)
    fecha_movimiento = Column(String(10), nullable=False)
    km_evento = Column(Float, default=0.0)
    horometro_evento = Column(Float, default=0.0)
    motivo_cambio = Column(String(255), default="Rotación preventiva")


class ReparacionLlanta(Base):
    __tablename__ = "reparaciones_llantas"

    id_reparacion_llanta = Column(Integer, primary_key=True, index=True)
    id_llanta = Column(Integer, ForeignKey("llantas.id_llanta"), nullable=False)
    tipo_actividad = Column(String(100), nullable=False)
    taller_proveedor = Column(String(150), nullable=False)
    costo_reparacion = Column(Float, default=0.0)
    fecha_actividad = Column(String(10), nullable=False)
    km_evento = Column(Float, default=0.0)
    observaciones = Column(String(255), default="")


class ChecklistVehicular(Base):
    __tablename__ = "checklists_vehiculares"

    id_checklist = Column(Integer, primary_key=True, index=True)
    id_vehiculo = Column(Integer, ForeignKey("vehiculos.id_vehiculo"), nullable=False)
    conductor = Column(String(150), nullable=False)
    fecha_inspeccion = Column(String(10), nullable=False)
    kilometraje = Column(Float, default=0.0)
    estado_documentos = Column(String(20), default="OK")
    estado_luces_exterior = Column(String(20), default="OK")
    estado_neumaticos = Column(String(20), default="OK")
    estado_niveles_motor = Column(String(20), default="OK")
    estado_equipos_seguridad = Column(String(20), default="OK")
    tiene_inconveniente = Column(Boolean, default=False)
    detalle_inconveniente = Column(Text, default="")

class Repuesto(Base):
    __tablename__ = "repuestos"

    id_repuesto = Column(Integer, primary_key=True, index=True)
    id_vehiculo = Column(Integer, ForeignKey("vehiculos.id_vehiculo"), nullable=False)
    nombre_repuesto = Column(String(150), nullable=False)
    fecha_instalacion = Column(String(10), nullable=False)
    precio_total = Column(Float, default=0.0)
    solicitante = Column(String(150), nullable=False)
    instalador = Column(String(150), nullable=False)
    # Agregar al final de models.py

class InspeccionRelevo(Base):
    __tablename__ = "inspecciones_relevo"

    id = Column(Integer, primary_key=True, index=True)
    vehiculo_id = Column(Integer, ForeignKey("vehiculos.id_vehiculo"), nullable=False)
    conductor_saliente_id = Column(String(150), nullable=False)
    conductor_entrante_id = Column(String(150), nullable=False)
    kilometraje_horometro = Column(Float, default=0.0)
    tipo_unidad = Column(String(50), nullable=False)  # "Volquete" o "Combi/Coaster/Minibús"
    checklist_json = Column(Text, nullable=False)     # Estructura JSON con el estado de los ítems
    observaciones_detalladas = Column(Text, default="")
    fotos_urls = Column(Text, default="")             # Cadena de URLs separadas por coma
    fecha_registro = Column(String(20), nullable=False)