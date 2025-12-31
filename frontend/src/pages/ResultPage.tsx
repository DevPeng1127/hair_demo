import React, { useState, useEffect } from 'react';
import { useParams } from 'react-router-dom';
import client from '../api/client';
import { BeforeAfterView } from '../components/BeforeAfterView';
import './UploadPage.css'; // Reuse styles

interface ResultMetadata {
    image_id: string;
    result_id: string;
    style_id: string;
    consultation_text: string;
}

export const ResultPage: React.FC = () => {
    const { resultId } = useParams<{ resultId: string }>();
    const [metadata, setMetadata] = useState<ResultMetadata | null>(null);
    const [error, setError] = useState<string | null>(null);

    useEffect(() => {
        if (!resultId) return;

        const fetchResult = async () => {
            try {
                const response = await client.get(`/api/result/${resultId}`);
                setMetadata(response.data);
            } catch (err) {
                setError('결과를 불러오는데 실패했습니다.');
                console.error(err);
            }
        };

        fetchResult();
    }, [resultId]);

    if (error) {
        return <div className="error-message">{error}</div>;
    }

    if (!metadata) {
        return <div>결과 로딩 중...</div>;
    }

    const originalImageUrl = `http://localhost:8000/api/image/original/${metadata.image_id}`;
    const resultImageUrl = `http://localhost:8000/api/image/result/${metadata.result_id}`;

    return (
        <div className="container">
            <div className="card">
                <h2>최종 결과</h2>
                <p>스타일: {metadata.style_id}</p>
                <BeforeAfterView beforeUrl={originalImageUrl} afterUrl={resultImageUrl} />
                <div className="consultation-text" style={{marginTop: '1rem'}}>
                    <h4>컨설팅 노트:</h4>
                    <p>{metadata.consultation_text}</p>
                </div>
            </div>
        </div>
    );
};
