import React, { useState } from 'react';

interface ImageUploaderProps {
    onImageUpload: (file: File) => void;
}

export const ImageUploader: React.FC<ImageUploaderProps> = ({ onImageUpload }) => {
    const [selectedFile, setSelectedFile] = useState<File | null>(null);
    const [error, setError] = useState<string | null>(null);

    const MAX_FILE_SIZE = 5 * 1024 * 1024; // 5MB
    const ALLOWED_FILE_TYPES = ['image/jpeg', 'image/png', 'image/gif', 'image/bmp', 'image/webp'];

    const handleFileChange = (event: React.ChangeEvent<HTMLInputElement>) => {
        if (event.target.files && event.target.files.length > 0) {
            const file = event.target.files[0];

            // Validate file type
            if (!ALLOWED_FILE_TYPES.includes(file.type)) {
                setError('잘못된 파일 형식입니다. JPEG, PNG, GIF, BMP, WEBP 이미지를 업로드해주세요.');
                setSelectedFile(null);
                return;
            }

            // Validate file size
            if (file.size > MAX_FILE_SIZE) {
                setError('파일 크기가 5MB를 초과합니다.');
                setSelectedFile(null);
                return;
            }

            setError(null);
            setSelectedFile(file);
            onImageUpload(file);
        } else {
            setSelectedFile(null);
            setError(null);
        }
    };

    return (
        <div>
            <input type="file" accept="image/*" onChange={handleFileChange} />
            {selectedFile && <p>선택된 파일: {selectedFile.name}</p>}
            {error && <p style={{ color: 'red' }}>{error}</p>}
        </div>
    );
};

