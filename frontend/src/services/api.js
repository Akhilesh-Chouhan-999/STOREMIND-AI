import axios from "axios";

const api = axios.create({
    baseURL: "https://akhileshx123-storemind-api.hf.space"
});

export default api;