from models.models import db, MetaMensual

SUCURSALES = ['Tijuana', 'Mexicali', 'Ensenada']
MESES_NOMBRES = [
    'Enero', 'Febrero', 'Marzo', 'Abril', 'Mayo', 'Junio',
    'Julio', 'Agosto', 'Septiembre', 'Octubre', 'Noviembre', 'Diciembre',
]


def get_config_data(anio):
    metas_bd = MetaMensual.query.filter_by(anio=anio).all()

    tabla_metas = {s: {m: 0.0 for m in range(1, 13)} for s in SUCURSALES}
    for meta in metas_bd:
        if meta.sucursal in tabla_metas:
            tabla_metas[meta.sucursal][meta.mes] = meta.monto

    totales_mes = {mes: sum(tabla_metas[s][mes] for s in SUCURSALES) for mes in range(1, 13)}
    totales_sucursal = {s: sum(tabla_metas[s][m] for m in range(1, 13)) for s in SUCURSALES}
    total_anio = sum(totales_mes.values())

    return {
        'anio': anio,
        'tabla_metas': tabla_metas,
        'sucursales': SUCURSALES,
        'meses': MESES_NOMBRES,
        'totales_mes': totales_mes,
        'totales_sucursal': totales_sucursal,
        'total_anio': total_anio,
    }


def save_config_data(form_data, anio):
    for sucursal in SUCURSALES:
        for mes in range(1, 13):
            try:
                monto = float(form_data.get(f'monto_{sucursal}_{mes}') or 0)
            except ValueError:
                monto = 0.0
            meta = MetaMensual.query.filter_by(sucursal=sucursal, mes=mes, anio=anio).first()
            if meta:
                meta.monto = monto
            else:
                db.session.add(MetaMensual(sucursal=sucursal, mes=mes, anio=anio, monto=monto))
    db.session.commit()
