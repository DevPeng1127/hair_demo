import axios from 'axios';

const client = axios.create({
    baseURL: '/api', // Proxy will handle this to http://localhost:8000/api
});

export const uploadImage = (file: File) => {
    const formData = new FormData();
    formData.append('file', file);
    return client.post('/upload', formData, {
        headers: {
            'Content-Type': 'multipart/form-data',
        },
    });
};

export const consultStyle = (imageId: string) => {
    return client.post('/consult', { image_id: imageId });
};

export const composeImage = (imageId: string, styleId: string) => {
    return client.post('/compose', { image_id: imageId, style_id: styleId });
};

export const getStyles = () => {
    return client.get('/styles');
};

export default client;