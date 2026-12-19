
import { Injectable, inject } from '@angular/core';
import { HttpClient, HttpParams } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class Proyectos {

  private http = inject(HttpClient);

  private apiUrl = 'http://127.0.0.1:8000/api';

  // Obtener proyectos con filtros y busqueda
  obtenerProyectos(
    cliente: string = '',
    estado: string = '',
    prioridad: string = '',
    buscar: string = ''
  ): Observable<any[]> {

    let params = new HttpParams();

    if (cliente) {
      params = params.set('cliente', cliente);
    }

    if (estado) {
      params = params.set('estado', estado);
    }

    if (prioridad) {
      params = params.set('prioridad', prioridad);
    }

    if (buscar) {
      params = params.set('buscar', buscar);
    }

    return this.http.get<any[]>(
      `${this.apiUrl}/proyectos/`,
      { params }
    );
  }

  // Obtener un proyecto
  obtenerProyecto(id: number): Observable<any> {
    return this.http.get<any>(
      `${this.apiUrl}/proyectos/${id}/`
    );
  }

  // Obtener clientes
  obtenerClientes(): Observable<any[]> {
    return this.http.get<any[]>(
      `${this.apiUrl}/clientes/`
    );
  }

  // Crear proyecto
  crearProyecto(datos: any): Observable<any> {
    return this.http.post<any>(
      `${this.apiUrl}/proyectos/`,
      datos
    );
  }

  // Actualizar estado del proyecto
  actualizarEstado(
    id: number,
    estado: string
  ): Observable<any> {

    return this.http.patch<any>(
      `${this.apiUrl}/proyectos/${id}/`,
      { estado }
    );
  }

  // Obtener entregables
  obtenerEntregables(): Observable<any[]> {
    return this.http.get<any[]>(
      `${this.apiUrl}/entregables/`
    );
  }

  // Registrar entregable
  crearEntregable(datos: any): Observable<any> {
    return this.http.post<any>(
      `${this.apiUrl}/entregables/`,
      datos
    );
  }

  // Actualizar estado del entregable
  actualizarEntregable(
    id: number,
    entregado: boolean
  ): Observable<any> {

    return this.http.patch<any>(
      `${this.apiUrl}/entregables/${id}/`,
      { entregado }
    );
  }

  // Obtener comentarios
  obtenerComentarios(): Observable<any[]> {
    return this.http.get<any[]>(
      `${this.apiUrl}/comentarios/`
    );
  }

  // Registrar comentario
  crearComentario(datos: any): Observable<any> {
    return this.http.post<any>(
      `${this.apiUrl}/comentarios/`,
      datos
    );
  }

  // Obtener notificaciones
  obtenerNotificaciones(): Observable<any> {
    return this.http.get<any>(
      `${this.apiUrl}/entregables/notificaciones/`
    );
  }

  // Obtener resumen estadistico
  obtenerResumen(): Observable<any> {
    return this.http.get<any>(
      `${this.apiUrl}/proyectos/resumen/`
    );
  }

}
