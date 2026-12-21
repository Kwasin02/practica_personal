const servicios = [
  { animal: 'Perro', servicio: 'Baño', precio: 25000 },
  { animal: 'Perro', servicio: 'Corte de uñas', precio: 15000 },
  { animal: 'Gato', servicio: 'Baño', precio: 30000 },
  { animal: 'Gato', servicio: 'Corte de uñas', precio: 18000 },
  { animal: 'Perro', servicio: 'Limpieza dental', precio: 20000 },
  { animal: 'Gato', servicio: 'Peluquería completa', precio: 40000 }
];

let html = `
  <table>
    <thead>
      <tr>
        <th>Animal</th>
        <th>Servicio</th>
        <th>Precio</th>
      </tr>
    </thead>
    <tbody>
`;

for (const s of servicios) {
  html += `
    <tr>
      <td>${s.animal}</td>
      <td>${s.servicio}</td>
      <td>$${s.precio}</td>
    </tr>
  `;
}

html += `</tbody></table>`;

window.addEventListener("scroll", () => {
    const header = document.querySelector("header");
    if (window.scrollY > 10) {
        header.classList.add("scrolled");
    } else {
        header.classList.remove("scrolled");
    }
});
const title = document.querySelector("h1");
title.style.transition = "transform 0.4s ease";

title.addEventListener("mouseover", () => {
    title.style.transform = "scale(1.05)";
});
title.addEventListener("mouseout", () => {
    title.style.transform = "scale(1)";
});


document.getElementById('servicios').innerHTML = html;
