import React, { useState, useRef, useEffect } from 'react';
import './BeforeAfterView.css';

interface BeforeAfterViewProps {
    beforeUrl: string;
    afterUrl: string;
}

export const BeforeAfterView: React.FC<BeforeAfterViewProps> = ({ beforeUrl, afterUrl }) => {
    const [sliderValue, setSliderValue] = useState(50);
    const containerRef = useRef<HTMLDivElement>(null);

    const handleSliderChange = (e: React.ChangeEvent<HTMLInputElement>) => {
        setSliderValue(Number(e.target.value));
    };

    useEffect(() => {
        const container = containerRef.current;
        if (container) {
            container.style.setProperty('--slider-position', `${sliderValue}%`);
        }
    }, [sliderValue]);

    return (
        <div className="before-after-container" ref={containerRef}>
            <div className="image-container">
                <img src={beforeUrl} alt="Before" className="before-image" />
                <img src={afterUrl} alt="After" className="after-image" />
            </div>
            <input
                type="range"
                min="0"
                max="100"
                value={sliderValue}
                onChange={handleSliderChange}
                className="slider"
            />
        </div>
    );
};