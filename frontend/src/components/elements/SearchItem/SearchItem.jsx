import './SearchItem.css'


function SearchItem({ key, value, setValue, item }) {

    function handleClick() {
        setValue(item)
    }

    return (
        <div className='search-item'>
            <li key={key} onClick={handleClick}>{value}</li>
        </div>
    )
}


export default SearchItem
