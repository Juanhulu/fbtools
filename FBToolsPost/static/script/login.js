document.getElementById("loginBtn").addEventListener("click", async function() {
    const cookieValue = document.getElementById("cookie").value;
    const UpdateStatus = document.getElementById("loginStatus");
    if (!cookieValue) {
        UpdateStatus.innerText = "Cookie tidak boleh kosong.";
    } else {
        showLoading();
        try {
            const response = await fetch("/api/login/", {
                method: "POST",
                body: btoa(JSON.stringify({ cookie: cookieValue }))
            })
            if (response.ok) {
                const data = await response.json();
                if (data.success) {
                    UpdateStatus.innerText = data.success.message;
                    sleep(2).then(() => {
                        window.location.href = "/";
                    });
                } else {
                    UpdateStatus.innerText = data.error.message;
                }
            } else {
                UpdateStatus.innerText = "Gagal menghubungi server.";
            }
        }
        catch (error) {
            UpdateStatus.innerText = "Terjadi kesalahan saat mengirim cookie.";
            console.error("Error:", error);
        }
    }
    hideLoading();
});

