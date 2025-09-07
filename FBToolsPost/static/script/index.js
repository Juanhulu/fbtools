
// Modal logic
const modalPostText = document.getElementById("modalPostText");
const modalPostImage = document.getElementById("modalPostImage");
const modalPostVideo = document.getElementById("modalPostVideo");
const modalConfirmLogout = document.getElementById("modalConfirmLogout");
const postTextBtn = document.getElementById("postTextBtn");
const postImageBtn = document.getElementById("postImageBtn");
const postVideoBtn = document.getElementById("postVideoBtn");
const logoutBtn = document.getElementById("logoutBtn");
const closeModalText = document.getElementById("closeModalText");
const closeModalImage = document.getElementById("closeModalImage");
const closeModalVideo = document.getElementById("closeModalVideo");
const closeModalLogout = document.getElementById("closeModalLogout");
const cancelLogoutBtn = document.getElementById("cancelLogoutBtn");

postTextBtn.onclick = () => { modalPostText.style.display = "flex"; };
postImageBtn.onclick = () => { modalPostImage.style.display = "flex"; };
postVideoBtn.onclick = () => { modalPostVideo.style.display = "flex"; };
logoutBtn.onclick = () => { modalConfirmLogout.style.display = "flex"; };
closeModalText.onclick = () => { modalPostText.style.display = "none"; };
closeModalImage.onclick = () => { modalPostImage.style.display = "none"; };
closeModalVideo.onclick = () => { modalPostVideo.style.display = "none"; };
closeModalLogout.onclick = () => { modalConfirmLogout.style.display = "none"; };
cancelLogoutBtn.onclick = () => { modalConfirmLogout.style.display = "none"; };


window.onclick = function(e) {
  if (e.target === modalPostText) modalPostText.style.display = "none";
  if (e.target === modalPostImage) modalPostImage.style.display = "none";
  if (e.target === modalConfirmLogout) modalConfirmLogout.style.display = "none";
};

// Save Gemini Key
document.getElementById("saveGeminiKey").addEventListener("click", async function() {
    showLoading();
    const geminiKey = document.getElementById("geminiKey").value;
    if (!geminiKey) {
        alert("Gemini API Key tidak boleh kosong.");
        return;
    }
    try {
        const response = await fetch("/api/save_gemini_key/", {
            method: "POST",
            body: btoa(JSON.stringify({ gemini_key: geminiKey }))
        });
        if (response.ok) {
            const data = await response.json();
            if (data.success) {
                alert(data.success.message);
            } else {
                alert(data.error.message);
            }
        } else {
            alert("Gagal menghubungi server.");
        }
    } catch (error) {
        console.error("Error:", error);
        alert("Terjadi kesalahan saat menyimpan Gemini API Key.");
    }
    hideLoading();
});

// Generate post text
document.getElementById("generateTextBtn").onclick = async function() {
    showLoading();
    const status = document.getElementById("postTextStatus");
    status.textContent = "Menghasilkan post...";
    try {
        const res = await fetch("/api/generate_caption/", {
            method: "POST",
            body: btoa(JSON.stringify({ author: "Juan Hulu" }))
        });
        const data = await res.json();
        if (data.success) {
            document.getElementById("postTextInput").value = data.success.text;
            status.textContent = "Post berhasil digenerate.";
        } else {
            status.textContent = data.error.message || "Gagal generate post.";
        }
    } catch {
        status.textContent = "Gagal menghubungi API.";
    }
    hideLoading();
};
document.getElementById("generateCaptionBtn").onclick = async function () {
    showLoading();
    const status = document.getElementById("postImageStatus");
    const imgEl = document.getElementById("imagePreview").querySelector("img");
    const src = imgEl ? imgEl.src : null;
    status.textContent = "Menghasilkan post...";
    let payload = { author: "Juan Hulu" };
    if (src && src.trim() !== "") {
        payload.image = src;
    }
    try {
        const res = await fetch("/api/generate_caption/", {
            method: "POST",
            body: btoa(JSON.stringify(payload))
        });

        const data = await res.json();

        if (data.success) {
            document.getElementById("captionInput").value = data.success.text;
            status.textContent = "Post berhasil digenerate.";
        } else {
            status.textContent = data.error?.message || "Gagal generate post.";
        }
    } catch {
        status.textContent = "Gagal menghubungi API.";
    }
    hideLoading();
};

document.getElementById("generateImageBtn").addEventListener("click", async function() {
    showLoading();
    const caption = document.getElementById("captionInput").value;
    const status = document.getElementById("postImageStatus");
    let payload = { author: "Juan Hulu" };
    if (caption && caption.trim() !== "") {
        payload.caption = caption;
    }
    status.textContent = "Menghasilkan gambar...";
    try {
        const res = await fetch("/api/generate_image/", {
            method: "POST",
            body: btoa(JSON.stringify(payload))
        });
        const data = await res.json();
        if (data.success && data.success.image) {
            const imgPrev = document.getElementById("imagePreview");
            imgPrev.innerHTML = `<img src="${data.success.image}" alt="Generated Image">`;
            imgPrev.style.display = "block";
            status.textContent = "Gambar berhasil digenerate.";
        } else {
            status.textContent = data.error?.message || "Gagal generate gambar.";
        }
    } catch {
        status.textContent = "Gagal menghubungi API.";
    }
    hideLoading();
})


// Posting post text
document.getElementById("postTextSubmit").onclick = async function() {
    showLoading();
    const text = document.getElementById("postTextInput").value;
    const status = document.getElementById("postTextStatus");
    if (!text) {
        status.textContent = "Isi post tidak boleh kosong.";
        hideLoading();
        return;
    }
    try {
        status.textContent = "Mengambil data";
        const user_data = await get_data();
        if (!user_data) {
            status.textContent = "Gagal mengambil data user.";
            hideLoading();
            return;
        }
        status.textContent = "Memposting.....";
        const res = await fetch("/api/create_post/", {
            method: "POST",
            body: btoa(unescape(encodeURIComponent(JSON.stringify({ user_data, text }))))
        });
        const data = await res.json();
        if (data.success) {
            status.textContent = data.success.message || "Berhasil diposting.";
            document.getElementById("postTextInput").value = "";
        } else {
            status.textContent = data.error?.message || "Gagal posting.";
        }
    } catch (error){
        status.textContent = error.message || "Gagal menghubungi API.";
    }
    hideLoading();
};



// Posting post image
document.getElementById("postImageSubmit").onclick = async function() {
    showLoading();
    const caption = document.getElementById("captionInput").value;
    const imgPrev = document.getElementById("imagePreview");
    const status = document.getElementById("postImageStatus");
    const imgTag = imgPrev.querySelector("img");
    if (!caption || !imgTag) {
        status.textContent = "Caption dan gambar harus diisi.";
        hideLoading();
        return;
    }
    try {
        status.textContent = "Mengambil data";
        const user_data = await get_data();
        if (!user_data) {
            status.textContent = "Gagal mengambil data user.";
            hideLoading();
            return;
        }
        status.textContent = "Memposting.....";
        const res = await fetch("/api/create_post/", {
            method: "POST",
            body: btoa(unescape(encodeURIComponent(JSON.stringify({ user_data, text: caption, image: imgTag.src }))))
        });
        const data = await res.json();
        if (data.success) {
            status.textContent = data.success.message || "Berhasil diposting.";
            document.getElementById("captionInput").value = "";
            imgPrev.innerHTML = "";
        } else {
            status.textContent = data.error?.message || "Gagal posting.";
        }
    } catch (error){
        console.error("Error:", error.message);
        status.textContent = "Gagal menghubungi API.";
    }
    hideLoading();
};

document.getElementById("confirmLogoutBtn").onclick = async function() {
    showLoading();
    try {
        const res = await fetch("/api/logout/", {
            method: "POST"
        });
        const data = await res.json();
        if (data.success) {
            window.location.href = "/login/";
        } else {
            alert("Gagal logout. Silakan coba lagi.");
        }
    } catch (error) {
        console.error("Error:", error);
        alert("Terjadi kesalahan saat logout.");
    }
};

// Info status post image
document.getElementById("postImageInfo").onclick = function() {
    const status = document.getElementById("postImageStatus");
    alert(status.textContent || "Belum ada status.");
};

document.getElementById("fetchVideoBtn").onclick = async function () {
    showLoading();
    const videourl = document.getElementById("input-url").value;
    const thumbnail_container = document.getElementById("thumbnailPreview");
    const videoOptions = document.getElementById("videoOptions");
    const sourceInput = document.getElementById("video-source-url");
    const captionInput = document.getElementById("caption");

    if (!videourl) {
        hideLoading();
        return;
    }

    try {
        const res = await fetch("/api/fetch_video_info/", {
            method: "POST",
            body: btoa(JSON.stringify({ url: videourl }))
        });

        const data = await res.json();

        if (data.success) {
            const info = data.success.info;
            console.log("Video Info:", info);
            const formats = info.available_formats || [];
            videoOptions.style.display = "flex";
            thumbnail_container.innerHTML = `
                <img src="${info.thumbnail}" alt="Thumbnail" 
                     style="max-width: 100%; border-radius: 12px; box-shadow: 0 4px 12px rgb(0 0 0 / 0.1);">
            `;
            captionInput.value = info.title || "";
            const formatSelect = document.getElementById("format");
            formatSelect.innerHTML = "";

            formats.forEach(item => {
                const option = document.createElement("option");
                option.value = item.url;           // value = URL video
                option.textContent = item.format; // tampilan = format
                formatSelect.appendChild(option);
            });
            if (formats.length > 0) {
                sourceInput.value = formats[0].url;
            }
            formatSelect.onchange = () => {
                const selectedUrl = formatSelect.value;
                console.log("Dipilih:", selectedUrl);
                sourceInput.value = selectedUrl;
            };
        }
    } catch (error) {
        console.error("Error:", error);
    }

    hideLoading();
};

document.getElementById("postVideoSubmit").onclick = async function() {
    showLoading();
    const caption = document.getElementById("caption").value;
    const videoUrl = document.getElementById("video-source-url").value;
    const status = document.getElementById("postVideoStatus");
    const type_post = document.getElementById("type-post").value;

    if (!caption || !videoUrl) {
        status.textContent = "Silahkan fetch video terlebih dahulu.";
        hideLoading();
        return;
    }

    try {
        status.textContent = "Mengambil token";
        const token = await get_token();
        if (!token) {
            status.textContent = "Gagal mengambil token.";
            hideLoading();
            return;
        }
        status.textContent = "Memposting.....";
        const res = await fetch("/api/post_video/", {
            method: "POST",
            body: btoa(unescape(encodeURIComponent(JSON.stringify({ token, text: caption, video: videoUrl, type: type_post }))))
        });
        const data = await res.json();
        if (data.success) {
            status.textContent = data.success.message || "Berhasil diposting.";
            document.getElementById("caption").value = "";
            document.getElementById("video-source-url").value = "";
            document.getElementById("thumbnailPreview").innerHTML = "";
            document.getElementById("videoOptions").style.display = "none";
        } else {
            status.textContent = data.error?.message || "Gagal posting.";
        }
    } catch (error){
        console.error("Error:", error.message);
        status.textContent = "Gagal menghubungi API.";
    }
    hideLoading();
};


async function get_data() {
    try {
        const response = await fetch("/api/get_data/", {
            method: "POST"
        });
        const data = await response.json();
        if (data.success) {
            return data.success;
        } else {
            console.error("Error:", data.error?.message || "Gagal mendapatkan data.");
            return null;
        }
    }
    catch (error) {
        console.error("Error:", error);
        return null;
    }
}
async function get_token() {
    try {
        const response = await fetch("/api/get_token/", {
            method: "POST"
        });
        const data = await response.json();
        if (data.success) {
            return data.success.token;
        } else {
            console.error("Error:", data.error?.message || "Gagal mendapatkan data.");
            return null;
        }
    }
    catch (error) {
        console.error("Error:", error);
        return null;
    }
}