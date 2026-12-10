package eu.kanade.tachiyomi.extension.en.examplesource

import eu.kanade.tachiyomi.source.model.FilterList
import eu.kanade.tachiyomi.source.model.MangasPage
import eu.kanade.tachiyomi.source.model.Page
import eu.kanade.tachiyomi.source.model.SChapter
import eu.kanade.tachiyomi.source.model.SManga
import keiyoushi.annotation.Source
import keiyoushi.source.KeiSource
import keiyoushi.source.SMangaUpdate
import okhttp3.HttpUrl

/**
 * Starter scaffold only. Implement the TODOs for the target website.
 *
 * Read the current Keiyoushi contribution guide before implementing:
 * https://github.com/keiyoushi/extensions-source/blob/main/CONTRIBUTING.md
 */
@Source
abstract class ExampleSource : KeiSource() {

    override suspend fun getPopularManga(page: Int): MangasPage =
        throw UnsupportedOperationException("TODO: implement popular manga")

    override suspend fun getLatestUpdates(page: Int): MangasPage =
        throw UnsupportedOperationException("TODO: implement latest updates")

    override suspend fun getSearchMangaList(
        page: Int,
        query: String,
        filters: FilterList,
    ): MangasPage = throw UnsupportedOperationException("TODO: implement search")

    override suspend fun getMangaByUrl(url: HttpUrl): SManga? =
        throw UnsupportedOperationException("TODO: implement manga details")

    override suspend fun getMangaUpdate(
        manga: SManga,
        chapters: List<SChapter>,
        fetchDetails: Boolean,
        fetchChapters: Boolean,
    ): SMangaUpdate = throw UnsupportedOperationException("TODO: implement manga updates")

    override suspend fun getPageList(chapter: SChapter): List<Page> =
        throw UnsupportedOperationException("TODO: implement chapter pages")
}
