import axios from 'axios'

import settings from './config'


const api = axios.create({
    baseURL: settings.apiUrl,
})


export default api
