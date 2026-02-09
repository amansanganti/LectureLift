function uploadAudio() {
  const fileInput = document.getElementById("audioFile");
  const status = document.getElementById("status");

  if (!fileInput.files.length) {
    status.innerText = "Please select an audio file.";
    return;
  }

  const formData = new FormData();
  formData.append("audio", fileInput.files[0]);

  status.innerText = "Uploading...";

  fetch("http://127.0.0.1:5000/upload", {
    method: "POST",
    body: formData
  })
    .then(res => res.json())
    .then(data => {
      status.innerText = data.message || "Uploaded!";
    })
    .catch(() => {
      status.innerText = "Upload failed.";
    });
}