import SearchItem from '../SearchItem/SearchItem'

import './SearchArea.css'


function SearchArea({ data, valueName, setValue }) {

    return (
			<div className={`search-area`}>
				<ul>
					{data.length > 0 ? (
						data.map(item => (
								<SearchItem
									key={item.ref || item.cityRef}
									itemKey={item.ref || item.cityRef}
									value={item[valueName]}
									setValue={setValue}
									item={item}
								/>
						))
					) : (
						<li key='no-results'>Результатів не знайдено</li>
					)}
				</ul>
			</div>
		) 
}


export default SearchArea
