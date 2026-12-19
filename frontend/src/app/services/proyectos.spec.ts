
import { TestBed } from '@angular/core/testing';
import { provideHttpClient } from '@angular/common/http';
import {
  provideHttpClientTesting,
  HttpTestingController
} from '@angular/common/http/testing';

import { Proyectos } from './proyectos';

describe('Servicio Proyectos', () => {

  let service: Proyectos;
  let httpMock: HttpTestingController;

  const apiUrl = 'http://127.0.0.1:8000/api';

  beforeEach(() => {
    TestBed.configureTestingModule({
      providers: [
        provideHttpClient(),
        provideHttpClientTesting()
      ]
    });

    service = TestBed.inject(Proyectos);
    httpMock = TestBed.inject(HttpTestingController);
  });

  afterEach(() => {
    httpMock.verify();
  });

  it('debe crear el servicio', () => {
    expect(service).toBeTruthy();
  });

  it('debe obtener los proyectos', () => {
    service.obtenerProyectos().subscribe(datos => {
      expect(datos).toEqual([]);
    });

    const req = httpMock.expectOne(
      `${apiUrl}/proyectos/`
    );

    expect(req.request.method).toBe('GET');
    req.flush([]);
  });

  it('debe enviar los filtros correctamente', () => {
    service.obtenerProyectos(
      'TecnoSur', 'EN_PROGRESO', 'ALTA', 'Sitio web'
    ).subscribe();

    const req = httpMock.expectOne(
      solicitud => solicitud.url === `${apiUrl}/proyectos/`
    );

    expect(req.request.params.get('cliente')).toBe('TecnoSur');
    expect(req.request.params.get('estado')).toBe('EN_PROGRESO');
    expect(req.request.params.get('prioridad')).toBe('ALTA');
    expect(req.request.params.get('buscar')).toBe('Sitio web');

    req.flush([]);
  });

  it('debe actualizar el estado de un proyecto', () => {
    service.actualizarEstado(1, 'FINALIZADO').subscribe();

    const req = httpMock.expectOne(
      `${apiUrl}/proyectos/1/`
    );

    expect(req.request.method).toBe('PATCH');
    expect(req.request.body).toEqual({
      estado: 'FINALIZADO'
    });

    req.flush({
      id: 1,
      estado: 'FINALIZADO'
    });
  });

});
