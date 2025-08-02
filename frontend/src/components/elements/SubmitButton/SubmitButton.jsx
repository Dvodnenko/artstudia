import './SubmitButton.css'


function SubmitButton({ text, style }) {

    return (
        <>
            <button type="submit" className="submit-button" style={style}>
                {text}
            </button>
        </>
    )
}


export default SubmitButton
