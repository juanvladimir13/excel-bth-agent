create table carrera (
  id int not null,
  nombre varchar(35) not null,
  cantidad_estudiantes int,
  unique(nombre),
  primary key(id)
);

create table estudiante (
  id int not null,
  nombres varchar(50) not null,
  apellidos varchar(50) not null,
  carrera_id int not null,
  foreign key (carrera_id)
  references carrera(id),
  primary key(id)
)
