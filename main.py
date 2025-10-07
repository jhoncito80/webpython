from flask import Flask, render_template, request, redirect, jsonify

import conexion as db
from conexion import create_connection

app = Flask(__name__)


@app.route('/home')
def home():
    return 'Hola - Jhon Avellaneda'


@app.route('/index')
def index():    
    return render_template('index.html')


@app.route('/')
def base():
    return render_template('base.html')


@app.route('/sedes')
def sedes():
    return render_template('sedes.html')


@app.route('/mision', methods=['GET', 'POST'])
def mision():
    if request.method == 'POST':
        # accept either idciudad/descrip or fallback names
        idciudad = request.form.get('idciudad') or request.form.get('codsede')
        descripcion = request.form.get('descrip') or request.form.get('desede')
        conn = db.create_connection()
        cursor = conn.cursor()
        sql = 'INSERT INTO ciudad (idciudad, descripcion) VALUES (%s, %s)'
        data = (idciudad, descripcion)
        try:
            cursor.execute(sql, data)
            conn.commit()
        except Exception as e:
            print(f'Error al insertar ciudad: {e}')
        finally:
            cursor.close()
            conn.close()

        return render_template('mision.html', idciudad=idciudad, descripcion=descripcion)

    return render_template('mision.html')


@app.route('/sedeok', methods=['GET', 'POST'])
def sedeok():
    if request.method == 'POST':
        codsede = request.form.get('codsede')
        desede = request.form.get('desede')
        dirsede = request.form.get('dirsede')
        conn = db.create_connection()
        cursor = conn.cursor()

        sql = 'INSERT INTO sede (idsede, descripcion, direccion) VALUES (%s, %s, %s)'
        data = (codsede, desede, dirsede)
        try:
            cursor.execute(sql, data)
            conn.commit()
        except Exception as e:
            print(f'Error al insertar sede: {e}')
            try:
                cursor.close()
            except Exception:
                pass
            try:
                conn.close()
            except Exception:
                pass
            return f'Error al insertar sede: {e}', 500
        finally:
            try:
                cursor.close()
            except Exception:
                pass
            try:
                conn.close()
            except Exception:
                pass

        return render_template('sedeok.html', codsede=codsede, desede=desede, dirsede=dirsede)

    return render_template('sedes.html')


@app.route('/vision')
def vision():
    return render_template('vision.html')


@app.route('/listasedes', methods=['GET'])
def listasedes():
    conn = db.create_connection()
    cursor = conn.cursor()
    
    sql = 'SELECT idsede, descripcion, direccion, idCuidad FROM sede'
    try:
        cursor.execute(sql)
        sedes = cursor.fetchall()
    except Exception as e:
        print(f'Error al obtener sedes: {e}')
        sedes = []
    finally:
        cursor.close()
        conn.close()

    return render_template('listasedes.html', sedes=sedes)


@app.route('/ciudad', methods=['GET', 'POST'])
def ciudad():
    if request.method == 'POST':
        idciudad = request.form.get('idciudad')
        descrip = request.form.get('descrip')
        conn = db.create_connection()
        cursor = conn.cursor()
        sql = 'INSERT INTO ciudad (idciudad, descripcion) VALUES (%s, %s)'
        data = (idciudad, descrip)
        try:
            cursor.execute(sql, data)
            conn.commit()
        except Exception as e:
            print(f'Error al insertar ciudad: {e}')
        finally:
            cursor.close()
            conn.close()

        return render_template('ciudad.html', idciudad=idciudad, descrip=descrip)

    return render_template('ciudad.html')


@app.route('/listaciudad', methods=['GET'])
def listaciudad():
    conn = db.create_connection()
    cursor = conn.cursor()
    sql = 'SELECT idciudad, descripcion FROM ciudad'
    try:
        cursor.execute(sql)
        ciudad = cursor.fetchall()
    except Exception as e:
        print(f'Error al obtener ciudades: {e}')
        ciudad = []
    finally:
        cursor.close()
        conn.close()

    return render_template('listaciudad.html', ciudad=ciudad)


@app.route('/eliminarciudad/<int:id_ciudad>', methods=['GET'])
def eliminar_ciudad(id_ciudad):
    try:
        conn = create_connection()
        cursor = conn.cursor()
        sql = 'DELETE FROM ciudad WHERE idciudad = %s'
        cursor.execute(sql, (id_ciudad,))
        conn.commit()
    except Exception as e:
        print(f'Error al eliminar ciudad: {e}')
    finally:
        cursor.close()
        conn.close()

    return redirect('/listaciudad')


@app.route('/eliminar/<codsede>', methods=['GET'])
def eliminar(codsede):
    try:
        conn = create_connection()
        cursor = conn.cursor()
        sql = 'DELETE FROM sede WHERE idsede = %s'
        cursor.execute(sql, (codsede,))
        conn.commit()
    except Exception as e:
        print(f'Error al eliminar sede: {e}')
    finally:
        cursor.close()
        conn.close()

    return redirect('/listasedes')


@app.route('/editarsede/<codsede>', methods=['GET', 'POST'])
def editarsede(codsede):
    conn = create_connection()
    cursor = conn.cursor()
    if request.method == 'POST':
        nuevo_codsede = request.form.get('codsede')
        nueva_descripcion = request.form.get('descripcion')
        nueva_direccion = request.form.get('direccion')
        try:
            sql = 'UPDATE sede SET idsede = %s, descripcion = %s, direccion = %s WHERE idsede = %s'
            data = (nuevo_codsede, nueva_descripcion, nueva_direccion, codsede)
            cursor.execute(sql, data)
            conn.commit()
        except Exception as e:
            print(f'Error al actualizar sede: {e}')
        finally:
            cursor.close()
            conn.close()

        return redirect('/listasedes')

    sql = 'SELECT idsede, descripcion, direccion FROM sede WHERE idsede = %s'
    cursor.execute(sql, (codsede,))
    sede = cursor.fetchone()
    cursor.close()
    conn.close()

    if sede:
        return render_template('editarsede.html', sede=sede)
    return 'Sede no encontrada', 404


@app.route('/editarciudad/<int:id_ciudad>', methods=['GET', 'POST'])
def editar_ciudad(id_ciudad):
    conn = create_connection()
    cursor = conn.cursor()
    if request.method == 'POST':
        nueva_descripcion = request.form.get('descrip')
        nueva_idciudad = request.form.get('idciudad')
        try:
            sql = 'UPDATE ciudad SET idciudad = %s, descripcion = %s WHERE idciudad = %s'
            data = (nueva_idciudad, nueva_descripcion, id_ciudad)
            cursor.execute(sql, data)
            conn.commit()
        except Exception as e:
            print(f'Error al actualizar ciudad: {e}')
        finally:
            cursor.close()
            conn.close()

        return redirect('/listaciudad')

    sql = 'SELECT idciudad, descripcion FROM ciudad WHERE idciudad = %s'
    cursor.execute(sql, (id_ciudad,))
    ciudad = cursor.fetchone()
    cursor.close()
    conn.close()

    if ciudad:
        return render_template('editarciudad.html', ciudad=ciudad)
    return 'Ciudad no encontrada', 404


@app.route('/health')
def health():
    try:
        conn = create_connection()
        if conn:
            conn.close()
            return jsonify(status='ok', db='connected')
    except Exception:
        pass
    return jsonify(status='ok', db='unavailable')


@app.route('/show_db/<db_name>')
def show_db(db_name):
    try:
        conn = create_connection()
        cursor = conn.cursor()
        cursor.execute(f"SHOW TABLES FROM `{db_name}`")
        tables = [row[0] for row in cursor.fetchall()]
        result = []
        for table in tables:
            cursor.execute(f"SELECT * FROM `{db_name}`.`{table}` LIMIT 10")
            rows = cursor.fetchall()
            cols = [d[0] for d in cursor.description] if cursor.description else []
            result.append((table, rows, cols))
        cursor.close()
        conn.close()
        return render_template('show_db.html', db_name=db_name, tables=result)
    except Exception as e:
        return f"Error al leer la base {db_name}: {e}", 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=81, debug=True)
