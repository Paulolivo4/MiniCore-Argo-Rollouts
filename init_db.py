from app import app, db
from models.vendedor import Vendedor
from models.venta import Venta
from models.regla import Regla
from datetime import datetime

def init_data():
    # Crear vendedores
    vendedores_data = [
        {'id': 1, 'nombre': 'Perico P'},
        {'id': 2, 'nombre': 'Zoila B'},
        {'id': 3, 'nombre': 'Aquiles C'},
        {'id': 4, 'nombre': 'Johny M'}
    ]
    
    # Crear ventas
    ventas_data = [
        {'fecha_venta': '2025-05-21', 'vendedor_id': 1, 'cuota_monto': 400.00},
        {'fecha_venta': '2025-05-29', 'vendedor_id': 2, 'cuota_monto': 600.00},
        {'fecha_venta': '2025-06-03', 'vendedor_id': 2, 'cuota_monto': 200.00},
        {'fecha_venta': '2025-06-09', 'vendedor_id': 1, 'cuota_monto': 300.00},
        {'fecha_venta': '2025-06-11', 'vendedor_id': 3, 'cuota_monto': 900.00},
        {'fecha_venta': '2025-06-15', 'vendedor_id': 4, 'cuota_monto': 1000.00},
        {'fecha_venta': '2025-06-20', 'vendedor_id': 1, 'cuota_monto': 1200.00},
        {'fecha_venta': '2025-06-25', 'vendedor_id': 2, 'cuota_monto': 800.00},
        {'fecha_venta': '2025-07-01', 'vendedor_id': 3, 'cuota_monto': 500.00},
        {'fecha_venta': '2025-07-05', 'vendedor_id': 4, 'cuota_monto': 700.00}
    ]
    
    # Crear reglas
    reglas_data = [
        {'id': 1, 'monto_minimo': 1000, 'porcentaje_comision': 0.115},
        {'id': 2, 'monto_minimo': 800, 'porcentaje_comision': 0.10},
        {'id': 3, 'monto_minimo': 600, 'porcentaje_comision': 0.06},
        {'id': 4, 'monto_minimo': 500, 'porcentaje_comision': 0.08}
    ]

    with app.app_context():
        # Recrear todas las tablas
        db.drop_all()
        db.create_all()
        
        # Insertar vendedores
        for vendedor_data in vendedores_data:
            vendedor = Vendedor(**vendedor_data)
            db.session.add(vendedor)
        db.session.commit()
        
        # Insertar ventas
        for venta_data in ventas_data:
            # Convertir la fecha de string a objeto date
            venta_data['fecha_venta'] = datetime.strptime(venta_data['fecha_venta'], '%Y-%m-%d').date()
            venta = Venta(**venta_data)
            db.session.add(venta)
        db.session.commit()
        
        # Insertar reglas
        for regla_data in reglas_data:
            regla = Regla(**regla_data)
            db.session.add(regla)
        db.session.commit()
        
        print("Database initialized successfully with all data!")

if __name__ == "__main__":
    init_data()