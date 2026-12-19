
import { Component, OnInit, inject, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { Proyectos } from './services/proyectos';

@Component({
  selector: 'app-root',
  imports: [CommonModule, FormsModule],
  templateUrl: './app.html',
  styleUrl: './app.css'
})
export class App implements OnInit {

  private servicio = inject(Proyectos);
  private cdr = inject(ChangeDetectorRef);

  titulo = 'FreeWorks';

  proyectos: any[] = [];
  clientes: any[] = [];
  notificaciones: any[] = [];

  resumen: any = {
    total_proyectos: 0,
    en_progreso: 0,
    finalizados: 0,
    pendientes: 0,
    atrasados: 0,
    total_entregables: 0,
    entregables_completados: 0,
    entregables_atrasados: 0,
    progreso_general: 0
  };

  // Filtros
  filtroCliente = '';
  filtroEstado = '';
  filtroPrioridad = '';
  busqueda = '';

  // Control de la interfaz
  cargando = false;
  error = '';
  mensaje = '';

  proyectoSeleccionado: any = null;

  mostrarNotificaciones = false;
  mostrarFormularioEntregable = false;
  mostrarFormularioComentario = false;
  mostrarFormularioProyecto = false;

  estados = [
    { valor: 'PENDIENTE', nombre: 'Pendiente' },
    { valor: 'EN_PROGRESO', nombre: 'En progreso' },
    { valor: 'FINALIZADO', nombre: 'Finalizado' },
    { valor: 'ATRASADO', nombre: 'Atrasado' }
  ];

  prioridades = [
    { valor: 'BAJA', nombre: 'Baja' },
    { valor: 'MEDIA', nombre: 'Media' },
    { valor: 'ALTA', nombre: 'Alta' }
  ];

  nuevoEntregable = {
    nombre: '',
    descripcion: '',
    fecha_entrega: '',
    archivo_simulado: '',
    entregado: false
  };

  nuevoComentario = '';

  nuevoProyecto = {
    cliente: 0,
    nombre: '',
    descripcion: '',
    fecha_inicio: '',
    fecha_entrega: '',
    estado: 'PENDIENTE',
    prioridad: 'MEDIA'
  };

  ngOnInit(): void {
    this.cargarDatos();
    this.cargarClientes();
  }

  // Cargar informacion general
  cargarDatos(): void {
    this.cargarProyectos();
    this.cargarResumen();
    this.cargarNotificaciones();
  }

  // Consultar proyectos
  cargarProyectos(): void {
    this.cargando = true;
    this.error = '';

    this.servicio.obtenerProyectos(
      this.filtroCliente,
      this.filtroEstado,
      this.filtroPrioridad,
      this.busqueda
    ).subscribe({
      next: (datos) => {
        this.proyectos = datos;
        this.cargando = false;
        this.cdr.markForCheck();
      },
      error: () => {
        this.error = 'No se pudieron cargar los proyectos.';
        this.cargando = false;
        this.cdr.markForCheck();
      }
    });
  }

  // Consultar clientes
  cargarClientes(): void {
    this.servicio.obtenerClientes().subscribe({
      next: (datos) => {
        this.clientes = datos;
        this.cdr.markForCheck();
      },
      error: () => {
        this.error = 'No se pudieron cargar los clientes.';
        this.cdr.markForCheck();
      }
    });
  }

  // Consultar indicadores
  cargarResumen(): void {
    this.servicio.obtenerResumen().subscribe({
      next: (datos) => {
        this.resumen = datos;
        this.cdr.markForCheck();
      },
      error: () => {
        this.error = 'No se pudo cargar el resumen.';
        this.cdr.markForCheck();
      }
    });
  }

  // Consultar notificaciones
  cargarNotificaciones(): void {
    this.servicio.obtenerNotificaciones().subscribe({
      next: (datos) => {
        this.notificaciones = datos.notificaciones;
        this.cdr.markForCheck();
      },
      error: () => {
        this.error = 'No se pudieron cargar las notificaciones.';
        this.cdr.markForCheck();
      }
    });
  }

  // Aplicar filtros
  aplicarFiltros(): void {
    this.cargarProyectos();
  }

  // Limpiar filtros
  limpiarFiltros(): void {
    this.filtroCliente = '';
    this.filtroEstado = '';
    this.filtroPrioridad = '';
    this.busqueda = '';
    this.cargarProyectos();
  }

  // Seleccionar proyecto
  seleccionarProyecto(proyecto: any): void {
    this.proyectoSeleccionado = proyecto;
    this.mostrarFormularioEntregable = false;
    this.mostrarFormularioComentario = false;
    this.nuevoComentario = '';
    this.reiniciarEntregable();
    this.error = '';
    this.mensaje = '';
  }

  // Actualizar detalle del proyecto
  actualizarDetalle(id: number): void {
    this.servicio.obtenerProyecto(id).subscribe({
      next: (datos) => {
        if (this.proyectoSeleccionado?.id === id) {
          this.proyectoSeleccionado = datos;
        }
        this.cdr.markForCheck();
      },
      error: () => {
        this.error = 'No se pudo actualizar el proyecto.';
        this.cdr.markForCheck();
      }
    });
  }

  // Cerrar detalle
  cerrarProyecto(): void {
    this.proyectoSeleccionado = null;
    this.mostrarFormularioEntregable = false;
    this.mostrarFormularioComentario = false;
  }

  // Cambiar estado manualmente
  cambiarEstado(id: number, estado: string): void {
    this.servicio.actualizarEstado(id, estado).subscribe({
      next: () => {
        this.cargarDatos();
        this.actualizarDetalle(id);
        this.mensaje = 'Estado actualizado correctamente.';
        this.cdr.markForCheck();
      },
      error: (err) => {
        this.mostrarError(err, 'No se pudo actualizar el estado.');
      }
    });
  }

  // Registrar proyecto
  guardarProyecto(): void {
    this.servicio.crearProyecto(this.nuevoProyecto).subscribe({
      next: () => {
        this.mostrarFormularioProyecto = false;
        this.nuevoProyecto = {
          cliente: 0,
          nombre: '',
          descripcion: '',
          fecha_inicio: '',
          fecha_entrega: '',
          estado: 'PENDIENTE',
          prioridad: 'MEDIA'
        };
        this.cargarDatos();
        this.mensaje = 'Proyecto registrado correctamente.';
        this.cdr.markForCheck();
      },
      error: (err) => {
        this.mostrarError(err, 'No se pudo registrar el proyecto.');
      }
    });
  }

  // Registrar entregable
  guardarEntregable(): void {
    if (!this.proyectoSeleccionado) {
      return;
    }

    const id = this.proyectoSeleccionado.id;

    const datos = {
      ...this.nuevoEntregable,
      proyecto: id
    };

    this.servicio.crearEntregable(datos).subscribe({
      next: () => {
        this.reiniciarEntregable();
        this.mostrarFormularioEntregable = false;
        this.cargarDatos();
        this.actualizarDetalle(id);
        this.mensaje = 'Entregable registrado correctamente.';
        this.cdr.markForCheck();
      },
      error: (err) => {
        this.mostrarError(err, 'No se pudo registrar el entregable.');
      }
    });
  }

  // Limpiar formulario de entregable
  reiniciarEntregable(): void {
    this.nuevoEntregable = {
      nombre: '',
      descripcion: '',
      fecha_entrega: '',
      archivo_simulado: '',
      entregado: false
    };
  }

  // Marcar entregable como completado o pendiente
  cambiarEntregable(entregable: any): void {
    const proyectoId = entregable.proyecto;

    this.servicio.actualizarEntregable(
      entregable.id,
      !entregable.entregado
    ).subscribe({
      next: () => {
        this.cargarDatos();
        this.actualizarDetalle(proyectoId);
        this.mensaje = 'Entregable actualizado correctamente.';
        this.cdr.markForCheck();
      },
      error: (err) => {
        this.mostrarError(err, 'No se pudo actualizar el entregable.');
      }
    });
  }

  // Registrar comentario
  guardarComentario(): void {
    if (!this.proyectoSeleccionado || !this.nuevoComentario.trim()) {
      return;
    }

    const id = this.proyectoSeleccionado.id;

    const datos = {
      proyecto: id,
      mensaje: this.nuevoComentario.trim()
    };

    this.servicio.crearComentario(datos).subscribe({
      next: () => {
        this.nuevoComentario = '';
        this.mostrarFormularioComentario = false;
        this.actualizarDetalle(id);
        this.cargarProyectos();
        this.mensaje = 'Comentario registrado correctamente.';
        this.cdr.markForCheck();
      },
      error: (err) => {
        this.mostrarError(err, 'No se pudo registrar el comentario.');
      }
    });
  }

  // Obtener nombre del estado
  nombreEstado(estado: string): string {
    return this.estados.find(
      e => e.valor === estado
    )?.nombre || estado;
  }

  // Obtener nombre de prioridad
  nombrePrioridad(prioridad: string): string {
    return this.prioridades.find(
      p => p.valor === prioridad
    )?.nombre || prioridad;
  }

  // Clase CSS segun estado
  claseEstado(estado: string): string {
    return estado.toLowerCase().replace(/_/g, '-');
  }

  // Mostrar errores de la API
  mostrarError(err: any, texto: string): void {
    this.mensaje = '';

    if (err.error && typeof err.error === 'object') {
      const detalle = Object.entries(err.error)
        .map(([campo, valor]) => `${campo}: ${valor}`)
        .join(' | ');

      this.error = detalle || texto;
    } else {
      this.error = texto;
    }

    this.cdr.markForCheck();
  }

}
