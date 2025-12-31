import axios from 'axios';

const client = axios.create({
    baseURL: 'http://localhost:8000',
});

export const uploadImage = (file: File) => {
    const formData = new FormData();
    formData.append('file', file);
    return client.post('/api/upload', formData, {
        headers: {
            'Content-Type': 'multipart/form-data',
        },
    });
};

export const consultStyle = (imageId: string) => {
    return client.post('/api/consult', { image_id: imageId });
};

export const composeImage = (imageId: string, styleId: string) => {
    return client.post('/api/compose', { image_id: imageId, style_id: styleId });
};

export const getStyles = () => {
    return client.get('/api/styles');
};

export default client;