
import { TestBed } from '@angular/core/testing';
import { of } from 'rxjs';
import { App } from './app';
import { Proyectos } from './services/proyectos';

describe('Dashboard FreeWorks', () => {

  const servicioSimulado = {
    obtenerProyectos: () => of([]),
    obtenerClientes: () => of([]),
    obtenerNotificaciones: () => of({
      total: 0,
      notificaciones: []
    }),
    obtenerResumen: () => of({
      total_proyectos: 0,
      en_progreso: 0,
      finalizados: 0,
      pendientes: 0,
      atrasados: 0,
      total_entregables: 0,
      entregables_completados: 0,
      entregables_atrasados: 0,
      progreso_general: 0
    })
  };

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [App],
      providers: [
        {
          provide: Proyectos,
          useValue: servicioSimulado
        }
      ]
    }).compileComponents();
  });

  it('debe crear el dashboard', () => {
    const fixture = TestBed.createComponent(App);
    expect(fixture.componentInstance).toBeTruthy();
  });

  it('debe mostrar el nombre FreeWorks', () => {
    const fixture = TestBed.createComponent(App);
    fixture.detectChanges();

    expect(fixture.nativeElement.textContent)
      .toContain('FreeWorks');
  });

  it('debe mostrar el panel general', () => {
    const fixture = TestBed.createComponent(App);
    fixture.detectChanges();

    expect(fixture.nativeElement.textContent)
      .toContain('Panel general');
  });

  it('debe limpiar los filtros de busqueda', () => {
    const fixture = TestBed.createComponent(App);
    const app = fixture.componentInstance;

    app.filtroCliente = 'TecnoSur';
    app.filtroEstado = 'EN_PROGRESO';
    app.filtroPrioridad = 'ALTA';
    app.busqueda = 'Sitio web';

    app.limpiarFiltros();

    expect(app.filtroCliente).toBe('');
    expect(app.filtroEstado).toBe('');
    expect(app.filtroPrioridad).toBe('');
    expect(app.busqueda).toBe('');
  });

  it('debe mostrar el nombre del estado', () => {
    const fixture = TestBed.createComponent(App);
    const app = fixture.componentInstance;

    expect(app.nombreEstado('EN_PROGRESO'))
      .toBe('En progreso');

    expect(app.nombreEstado('FINALIZADO'))
      .toBe('Finalizado');
  });

});
