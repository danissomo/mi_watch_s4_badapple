const file = require('@system.file')
const unpackDataset = require("./unbin.js")
export default{
    async  UnzipDataV2(data_path, res_path, notify, begin_from = 0, logger  = default_logger){
        const metadata = await this.LoadMeta(`${data_path}/meta.txt`, logger)
        try {
            return unpackDataset.render_frames(`${data_path}/${metadata['file']}`, res_path, metadata, notify, logger)
        } catch (error) {
            logger(String(error))
        }
    },
    async LoadMeta(srcUri, logger = default_logger){
        return new Promise( (resolve, reject) =>{
            file.readText({
                uri: srcUri,
                success: function(data) {
                  logger(`readed ${srcUri}`)
                  resolve(JSON.parse(data.text))
                  data = null
                },
                fail: function(data, code) {
                  logger(`read ${srcUri} failed ${data} ${code}`)
                  reject(code)
                }, 
                encoding : 'UTF-8'
            })
        } )
    }
}

function default_logger(msg){
    console.log(msg)
}

