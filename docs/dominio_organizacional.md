# Dominio organizacional de SGSI Assistant

## Propósito

SGSI Assistant es una plataforma de apoyo para la implementación y gestión de
Sistemas de Gestión de Seguridad de la Información basados en ISO/IEC 27001.

La plataforma permitirá recopilar información sobre la organización, sus sedes,
áreas, procesos, activos, riesgos y controles. Global de Encendidos S.A.S. será
el primer caso de estudio, aunque la arquitectura se diseñará para admitir otras
organizaciones en el futuro.

## Entidades iniciales

| Entidad | Descripción |
|---|---|
| Organización | Empresa o entidad que implementa el SGSI. |
| Sede | Ubicación física u operativa de una organización. |
| Área | Dependencia funcional, como gerencia, área técnica o contabilidad. |
| Proceso | Conjunto de actividades relacionadas con un objetivo organizacional. |
| Usuario | Persona autorizada para consultar o modificar información. |
| Activo | Información, equipo, software, servicio o conocimiento que tiene valor. |

## Relaciones principales

- Una organización puede tener varias sedes.
- Una organización puede tener varias áreas.
- Una organización puede tener varios procesos.
- Cada área pertenece a una organización.
- Un proceso pertenece a una organización y puede estar asignado a un área.
- Posteriormente, los activos, riesgos, controles y usuarios estarán relacionados
  con la organización correspondiente.

## Decisión arquitectónica

El sistema se diseña como una plataforma multiempresa. Por esta razón, los datos
del SGSI no estarán asociados directamente con Global de Encendidos, sino con
una entidad genérica denominada Organización.

Global de Encendidos S.A.S. será el primer registro real utilizado para validar
el funcionamiento del sistema y desarrollar las entregas académicas.