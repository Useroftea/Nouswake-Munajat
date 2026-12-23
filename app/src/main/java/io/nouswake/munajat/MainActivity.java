package io.nouswake.munajat;

import android.app.Activity;
import android.content.Intent;
import android.graphics.Color;
import android.os.*;
import android.speech.tts.TextToSpeech;
import android.speech.tts.UtteranceProgressListener;
import android.view.*;
import android.webkit.*;
import java.io.*;
import java.util.*;

/** A window for the offline screens in assets, plus the few things only Android can do. */
public final class MainActivity extends Activity {
    private static final String HOST="munajat.nouswake.invalid";
    private static final Map<String,String> TYPES=Map.of("html","text/html","css","text/css","js","text/javascript","woff2","font/woff2");
    private WebView web;
    private TextToSpeech tts;
    private boolean ready;

    @Override protected void onCreate(Bundle state){
        super.onCreate(state);
        Window w=getWindow();
        w.setStatusBarColor(Color.TRANSPARENT);
        w.setNavigationBarColor(Color.TRANSPARENT);
        if(Build.VERSION.SDK_INT>=30)w.setDecorFitsSystemWindows(false);
        else w.getDecorView().setSystemUiVisibility(View.SYSTEM_UI_FLAG_LAYOUT_STABLE|View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN|View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
        web=new WebView(this);
        web.setBackgroundColor(getColor(R.color.paper));
        web.setOverScrollMode(View.OVER_SCROLL_NEVER);
        web.setVerticalScrollBarEnabled(false);
        WebSettings s=web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);          // favourites and choices
        s.setAllowFileAccess(false);
        s.setAllowContentAccess(false);
        s.setBlockNetworkLoads(true);          // the screens themselves never go online
        s.setTextZoom(100);                    // the app has its own text size and grandma mode
        web.setOnLongClickListener(v->true);
        web.setHapticFeedbackEnabled(false);
        web.setWebViewClient(new WebViewClient(){
            @Override public boolean shouldOverrideUrlLoading(WebView v,WebResourceRequest r){return true;}
            @Override public WebResourceResponse shouldInterceptRequest(WebView v,WebResourceRequest r){return serve(r.getUrl());}
            @Override public void onPageFinished(WebView v,String url){v.requestApplyInsets();}
            @Override public boolean onRenderProcessGone(WebView v,RenderProcessGoneDetail d){recreate();return true;}
        });
        web.addJavascriptInterface(new Bridge(),"Native");
        android.widget.FrameLayout frame=new android.widget.FrameLayout(this);
        frame.addView(web);
        frame.setOnApplyWindowInsetsListener((v,in)->{
            int top,bottom,keys;
            if(Build.VERSION.SDK_INT>=30){
                android.graphics.Insets b=in.getInsets(WindowInsets.Type.systemBars()|WindowInsets.Type.displayCutout());
                top=b.top;bottom=b.bottom;keys=in.getInsets(WindowInsets.Type.ime()).bottom;
                v.setPadding(b.left,0,b.right,keys);
            }else{
                top=in.getSystemWindowInsetTop();bottom=in.getSystemWindowInsetBottom();
                keys=bottom>in.getStableInsetBottom()?bottom:0;
                v.setPadding(in.getSystemWindowInsetLeft(),0,in.getSystemWindowInsetRight(),keys);
            }
            float d=getResources().getDisplayMetrics().density;
            js("window.insets&&insets("+Math.round(top/d)+","+(keys>0?0:Math.round(bottom/d))+")");
            return in;
        });
        setContentView(frame);
        if(Build.VERSION.SDK_INT>=33)getOnBackInvokedDispatcher().registerOnBackInvokedCallback(0,this::goBack);
        web.loadUrl("https://"+HOST+"/index.html");
        startVoice();
    }
    /** Files come only from inside the app. Anything else gets an empty answer. */
    private WebResourceResponse serve(android.net.Uri u){
        try{
            if(!HOST.equals(u.getHost()))throw new FileNotFoundException();
            String p=u.getPath().substring(1);
            InputStream in=getAssets().open(p);
            return new WebResourceResponse(TYPES.getOrDefault(p.substring(p.lastIndexOf('.')+1),"application/octet-stream"),p.endsWith("woff2")?null:"utf-8",in);
        }catch(IOException e){
            return new WebResourceResponse("text/plain","utf-8",404,"Not found",Map.of(),new ByteArrayInputStream(new byte[0]));
        }
    }
    private void js(String code){runOnUiThread(()->{if(web!=null)web.evaluateJavascript(code,null);});}
    private void goBack(){
        web.evaluateJavascript("munajatBack()",r->{if(!"true".equals(r))moveTaskToBack(true);});
    }
    @SuppressWarnings("deprecation") @Override public void onBackPressed(){goBack();}

    private void startVoice(){
        tts=new TextToSpeech(this,status->{
            ready=status==TextToSpeech.SUCCESS;
            if(ready)tts.setOnUtteranceProgressListener(new UtteranceProgressListener(){
                @Override public void onStart(String id){}
                @Override public void onDone(String id){if("last".equals(id))js("voiceDone()");}
                @Override public void onError(String id){js("voiceDone()");}
            });
        });
    }
    private boolean tamil(){
        for(Locale l:new Locale[]{new Locale("ta","LK"),new Locale("ta","IN"),new Locale("ta")})
            if(tts.isLanguageAvailable(l)>=TextToSpeech.LANG_AVAILABLE&&tts.setLanguage(l)>=TextToSpeech.LANG_AVAILABLE)return true;
        return false;
    }
    @Override protected void onPause(){super.onPause();if(tts!=null)tts.stop();js("window.voiceDone&&voiceDone()");}
    @Override protected void onDestroy(){
        if(tts!=null)tts.shutdown();
        if(web!=null){web.destroy();web=null;}
        super.onDestroy();
    }

    final class Bridge {
        @JavascriptInterface public String version(){
            try{return getPackageManager().getPackageInfo(getPackageName(),0).versionName;}catch(Exception e){return "";}
        }
        @JavascriptInterface public void speak(String text,double rate){runOnUiThread(()->{
            if(!ready||!tamil()){js("voiceMissing()");return;}
            tts.setSpeechRate((float)rate);
            // sentence by sentence, since voices limit how much they take at once
            String[] parts=text.split("(?<=[.!?;])\\s+");
            for(int i=0;i<parts.length;i++)
                tts.speak(parts[i],i==0?TextToSpeech.QUEUE_FLUSH:TextToSpeech.QUEUE_ADD,null,i==parts.length-1?"last":"part");
        });}
        @JavascriptInterface public void hush(){if(tts!=null)tts.stop();}
        @JavascriptInterface public void voices(){runOnUiThread(()->{
            try{startActivity(new Intent("com.android.settings.TTS_SETTINGS"));}
            catch(Exception e){startActivity(new Intent(android.provider.Settings.ACTION_SETTINGS));}
        });}
        @JavascriptInterface public void share(String text){runOnUiThread(()->
            startActivity(Intent.createChooser(new Intent(Intent.ACTION_SEND).setType("text/plain").putExtra(Intent.EXTRA_TEXT,text),null)));}
        @JavascriptInterface public void buzz(int ms){
            Vibrator v=getSystemService(Vibrator.class);
            if(v!=null&&v.hasVibrator())v.vibrate(VibrationEffect.createOneShot(Math.max(1,Math.min(ms,100)),VibrationEffect.DEFAULT_AMPLITUDE));
        }
        /** Asks GitHub which release is newest. /latest redirects to /tag/v1.2.3, so nothing is downloaded or sent. */
        @JavascriptInterface public void newest(){new Thread(()->{
            String found;                          // a version, "none" = nothing newer published, "busy" = GitHub had a problem, "" = no connection
            try{
                java.net.HttpURLConnection c=(java.net.HttpURLConnection)new java.net.URL(getString(R.string.releases)+"/latest").openConnection();
                c.setInstanceFollowRedirects(false);c.setRequestMethod("HEAD");c.setConnectTimeout(8000);c.setReadTimeout(8000);
                c.setRequestProperty("User-Agent","Munajat");
                int code=c.getResponseCode();String to=c.getHeaderField("Location");c.disconnect();
                java.util.regex.Matcher m=java.util.regex.Pattern.compile("/releases/tag/v(\\d+\\.\\d+\\.\\d+)$").matcher(to==null?"":to);
                found=m.find()?m.group(1):code==404||to!=null&&to.endsWith("/releases")?"none":"busy";
            }catch(Exception e){found="";}
            String r=found;js("window.newestIs&&newestIs('"+r+"')");
        }).start();}
        /** Hands the new APK to the browser; Android then asks before installing it. */
        @JavascriptInterface public void getNew(String v){
            if(!v.matches("\\d+\\.\\d+\\.\\d+"))return;
            String url=getString(R.string.releases)+"/download/v"+v+"/Munajat-"+v+".apk";
            runOnUiThread(()->{
                try{startActivity(new Intent(Intent.ACTION_VIEW,android.net.Uri.parse(url)));}
                catch(android.content.ActivityNotFoundException e){js("noBrowser()");}
            });
        }
        /** Keeps the screen on while a dua is open. */
        @JavascriptInterface public void awake(boolean on){runOnUiThread(()->{
            if(on)getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
            else getWindow().clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        });}
        @JavascriptInterface public void bars(String color,boolean night){runOnUiThread(()->{
            int c=Color.parseColor(color);
            web.setBackgroundColor(c);
            View d=getWindow().getDecorView();d.setBackgroundColor(c);
            int f=View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR|View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR;
            d.setSystemUiVisibility(night?d.getSystemUiVisibility()&~f:d.getSystemUiVisibility()|f);
        });}
    }
}
