// ── Bootstrap form validation ──
(function () {
  'use strict'
  const forms = document.querySelectorAll('.needs-validation')
  forms.forEach(function (form) {
    form.addEventListener('submit', function (event) {
      if (!form.checkValidity()) {
        event.preventDefault()
        event.stopPropagation()
      }
      form.classList.add('was-validated')
    }, false)
  })
})()

// ── Delete confirm modal ──
function confirmDelete(clientId, clientName) {
  const modal = new bootstrap.Modal(document.getElementById('deleteModal'))
  document.getElementById('deleteClientName').textContent = clientName
  document.getElementById('deleteForm').action = `/clients/${clientId}/delete`
  modal.show()
}
