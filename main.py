from fastapi import FastAPI
from fastapi import HTTPException
import asyncio

from database import get_connection

app = FastAPI()


@app.post("/citas")
async def create_cita(paciente: str, fecha: str):
    await asyncio.sleep(2)

    conn = await get_connection()
    cursor = await conn.cursor()

    query = """
    INSERT INTO citas (paciente, fecha, estado)
    VALUES (%s, %s, %s)
    """

    await cursor.execute(query, (paciente, fecha, 'activa'))
    await conn.commit()

    await cursor.close()
    conn.close()

    return {"mensaje": "Cita creada exitosamente"}


@app.get("/citas")
async def listar_citas():

    conn = await get_connection()
    cursor = await conn.cursor()

    query = "SELECT * FROM citas"

    await cursor.execute(query)
    citas = await cursor.fetchall()

    await cursor.close()
    conn.close()

    return citas


@app.get("/citas/{paciente}")
async def buscar_cita(paciente: str):

    conn = await get_connection()
    cursor = await conn.cursor()

    query = "SELECT * FROM citas WHERE paciente = %s"

    await cursor.execute(query, (paciente,))
    cita = await cursor.fetchone()

    await cursor.close()
    conn.close()

    if not cita:
        raise HTTPException(
            status_code=404,
            detail="Cita no encontrada"
        )

    return cita


@app.delete("/citas/{id}")
async def cancelar_cita(id: int):

    conn = await get_connection()
    cursor = await conn.cursor()

    query = "UPDATE citas SET estado = 'cancelada' WHERE id = %s"

    await cursor.execute(query, (id,))
    await conn.commit()

    await cursor.close()
    conn.close()

    return {"mensaje": "Cita cancelada"}





@app.put("/citas/{id}")
async def actualizar_fecha(id: int, nueva_fecha: str):

    conn = await get_connection()
    cursor = await conn.cursor()

    query = "UPDATE citas SET fecha = %s WHERE id = %s"

    await cursor.execute(query, (nueva_fecha, id))
    await conn.commit()

    await cursor.close()
    conn.close()

    return {"mensaje": "Fecha de cita actualizada"}



@app.delete("/citas/eliminar/{id}")
async def eliminar_cita(id: int):

    conn = await get_connection()
    cursor = await conn.cursor()

    query = "DELETE FROM citas WHERE id = %s"

    await cursor.execute(query, (id,))
    await conn.commit()

    await cursor.close()
    conn.close()

    return {"mensaje": "Cita eliminada definitivamente"}



@app.get("/citas/fecha/{fecha}")
async def listar_por_fecha(fecha: str):

    conn = await get_connection()
    cursor = await conn.cursor()

    query = "SELECT * FROM citas WHERE fecha = %s"

    await cursor.execute(query, (fecha,))
    citas = await cursor.fetchall()

    await cursor.close()
    conn.close()

    return citas