// Makbuz önizleme fonksiyonu
function previewMakbuz(input) {
  if (input.files && input.files[0]) {
    const reader = new FileReader();
    reader.onload = function (e) {
      const preview = document.getElementById("makbuz-preview");
      if (preview) {
        preview.src = e.target.result;
        preview.style.display = "block";
      }
    };
    reader.readAsDataURL(input.files[0]);
  }
}

// Dosya boyutu kontrolü (5MB)
function checkFileSize(input) {
  if (input.files && input.files[0]) {
    const fileSize = input.files[0].size / 1024 / 1024; // MB cinsinden
    if (fileSize > 5) {
      alert("Dosya boyutu 5MB'dan büyük olamaz!");
      input.value = "";
      return false;
    }
  }
  return true;
}

// Tarih formatı kontrolü
function formatDate(date) {
  const d = new Date(date);
  const day = d.getDate().toString().padStart(2, "0");
  const month = (d.getMonth() + 1).toString().padStart(2, "0");
  const year = d.getFullYear();
  return `${day}.${month}.${year}`;
}

// Para formatı
function formatMoney(amount) {
  return new Intl.NumberFormat("tr-TR", {
    style: "currency",
    currency: "TRY",
  }).format(amount);
}

// Sayfa yüklendiğinde çalışacak kodlar
document.addEventListener("DOMContentLoaded", function () {
  // Makbuz yükleme alanı için event listener
  const makbuzInput = document.getElementById("id_makbuz_dosyasi");
  if (makbuzInput) {
    makbuzInput.addEventListener("change", function () {
      if (checkFileSize(this)) {
        previewMakbuz(this);
      }
    });
  }

  // Tarih alanları için datepicker
  // const dateInputs = document.querySelectorAll('input[type="date"]');
  // dateInputs.forEach((input) => {
  //   input.addEventListener("change", function () {
  //     this.value = formatDate(this.value);
  //   });
  // });

  // Para alanları için format
  /*  const moneyInputs = document.querySelectorAll('input[type="number"]');
  moneyInputs.forEach((input) => {
    input.addEventListener("blur", function () {
      this.value = formatMoney(this.value);
    });
  }); */

  // Alert mesajlarını otomatik kapat
  const alerts = document.querySelectorAll(".alert");
  alerts.forEach((alert) => {
    setTimeout(() => {
      alert.style.opacity = "0";
      setTimeout(() => {
        alert.remove();
      }, 500);
    }, 5000);
  });
});
