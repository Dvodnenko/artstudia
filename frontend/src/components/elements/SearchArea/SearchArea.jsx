import SearchItem from '../SearchItem/SearchItem'

import './SearchArea.css'


function SearchArea({ data, valueName, setValue }) {

    return (
        <div className={`search-area`}>
            <ul>
                {data.length > 0 ? data.map((item, index) => (
                    <SearchItem key={index} value={item[valueName]} setValue={setValue} item={item}/>
                )) :
                <li key='#'>No results found</li>}
            </ul>
        </div>
    ) 
}


export default SearchArea
