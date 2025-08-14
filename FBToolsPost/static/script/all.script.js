function showLoading() {
    const loading = document.getElementById("loading");
    loading.style.display = "flex";
}
function hideLoading() {
    const loading = document.getElementById("loading");
    loading.style.display = "none";
}
function sleep(second) {
    return new Promise(resolve => setTimeout(resolve, second * 1000));
}
