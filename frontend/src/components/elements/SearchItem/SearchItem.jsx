import './SearchItem.css'


function SearchItem({ itemKey, value, setValue, item }) {

    function handleClick() {
        setValue(item)
    }

    return (
			<li className='search-item' key={itemKey} onClick={handleClick}>
				{value}
			</li>
		)
}


export default SearchItem
