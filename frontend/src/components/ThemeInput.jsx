import { useState } from "react";

function ThemeInput({onSubmit}) {
    const [theme, setTheme] = useState("")
    const [error, setError] = useState("")

    const handleSubmit = (e) => {
        e.preventDefault();

        if (!theme.trim()){
            setError("Please enter a theme name");
        }
        onSubmit(theme);
    }

    return (
        <>
            <div>
                <h2>Generator your Adventure</h2>
                <p>Enter a theme to generate your interactive story</p>
                <form onSubmit={handleSubmit}>
                    <input type="text"
                        value={theme}
                        onChange={(e) => setTheme(e.target.value)}
                        placeholder="Enter a theme" />
                        
                        {error && <p>{error}</p>}
                        <button type="submit">
                            Generate Story
                        </button>
                </form>
            </div>
        </>
    )
    
}

export default ThemeInput