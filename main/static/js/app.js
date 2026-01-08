let fields = [];

function addField() {
  fields.push({ label: "", field_type: "text", order: fields.length });
  renderFields();
}

function renderFields() {
  document.getElementById("fields").innerHTML =
    fields.map((f, i) => `
      <input placeholder="Label" onchange="fields[${i}].label=this.value">
      <select onchange="fields[${i}].field_type=this.value">
        <option>text</option>
        <option>number</option>
        <option>date</option>
        <option>password</option>
      </select>
    `).join("");
}

function saveForm() {
  fetch("/api/forms/", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "Authorization": `Bearer ${token}`
    },
    body: JSON.stringify({
      name: document.getElementById("formName").value,
      fields: fields
    })
  }).then(() => alert("Form saved"));
}
